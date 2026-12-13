"""Crea en Google Ads la campaña de Navidad 2026 de Colstorage, en PAUSA.

Uso:
    python crear_campana.py --validar   # Google revisa todo y no crea nada
    python crear_campana.py             # crea la campaña en pausa (no gasta)
    python crear_campana.py --activar   # pone la campaña a correr (empieza a gastar)

Credenciales: variables de entorno (ver README.md de esta carpeta)
    GOOGLE_ADS_DEVELOPER_TOKEN, GOOGLE_ADS_CLIENT_ID, GOOGLE_ADS_CLIENT_SECRET,
    GOOGLE_ADS_REFRESH_TOKEN, GOOGLE_ADS_CUSTOMER_ID y, si se usa una cuenta
    de administrador (MCC), GOOGLE_ADS_LOGIN_CUSTOMER_ID.
"""

import argparse
import datetime
import os
import sys

import campana as C

MICROS = 1_000_000


def revisar_textos():
    """Falla antes de llamar a Google si algún texto pasa los límites."""
    errores = []

    def tope(texto, maximo, donde):
        if len(texto) > maximo:
            errores.append(f"{donde}: '{texto}' tiene {len(texto)} caracteres (máx. {maximo})")

    for g in C.GRUPOS:
        titulos = g["titulos"] + C.TITULOS_COMUNES
        descripciones = [g["descripcion"]] + C.DESCRIPCIONES_COMUNES
        if not 3 <= len(titulos) <= 15:
            errores.append(f"{g['nombre']}: {len(titulos)} títulos (entre 3 y 15)")
        if not 2 <= len(descripciones) <= 4:
            errores.append(f"{g['nombre']}: {len(descripciones)} descripciones (entre 2 y 4)")
        if len(set(t.lower() for t in titulos)) != len(titulos):
            errores.append(f"{g['nombre']}: hay títulos repetidos")
        for t in titulos:
            tope(t, 30, f"Título ({g['nombre']})")
        for d in descripciones:
            tope(d, 90, f"Descripción ({g['nombre']})")
        for r in g["ruta"]:
            tope(r, 15, f"Ruta ({g['nombre']})")
    for texto, l1, l2, _ in C.SITELINKS:
        tope(texto, 25, "Sitelink")
        tope(l1, 35, "Sitelink línea 1")
        tope(l2, 35, "Sitelink línea 2")
    for t in C.TEXTOS_DESTACADOS:
        tope(t, 25, "Texto destacado")
    for v in C.FRAGMENTO[1]:
        tope(v, 25, "Fragmento")
    if errores:
        sys.exit("Textos fuera de límite:\n  " + "\n  ".join(errores))


def cliente():
    from google.ads.googleads.client import GoogleAdsClient

    faltan = [
        v
        for v in (
            "GOOGLE_ADS_DEVELOPER_TOKEN",
            "GOOGLE_ADS_CLIENT_ID",
            "GOOGLE_ADS_CLIENT_SECRET",
            "GOOGLE_ADS_REFRESH_TOKEN",
            "GOOGLE_ADS_CUSTOMER_ID",
        )
        if not os.environ.get(v)
    ]
    if faltan:
        sys.exit("Faltan estas variables de entorno: " + ", ".join(faltan))
    config = {
        "developer_token": os.environ["GOOGLE_ADS_DEVELOPER_TOKEN"],
        "client_id": os.environ["GOOGLE_ADS_CLIENT_ID"],
        "client_secret": os.environ["GOOGLE_ADS_CLIENT_SECRET"],
        "refresh_token": os.environ["GOOGLE_ADS_REFRESH_TOKEN"],
        "use_proto_plus": True,
    }
    login = os.environ.get("GOOGLE_ADS_LOGIN_CUSTOMER_ID", "").replace("-", "")
    if login:
        config["login_customer_id"] = login
    cid = os.environ["GOOGLE_ADS_CUSTOMER_ID"].replace("-", "")
    return GoogleAdsClient.load_from_dict(config), cid


def buscar(client, cid, consulta):
    ga = client.get_service("GoogleAdsService")
    return list(ga.search(customer_id=cid, query=consulta))


def geo_ciudad(client):
    svc = client.get_service("GeoTargetConstantService")
    req = client.get_type("SuggestGeoTargetConstantsRequest")
    req.locale = "es"
    req.country_code = C.CAMPANA["pais"]
    req.location_names.names.append(C.CAMPANA["ciudad"])
    for s in svc.suggest_geo_target_constants(request=req).geo_target_constant_suggestions:
        g = s.geo_target_constant
        if g.country_code == C.CAMPANA["pais"] and g.target_type == "City":
            print(f"Ubicación: {g.canonical_name} ({g.resource_name})")
            return g.resource_name
    sys.exit(f"No encontré la ciudad {C.CAMPANA['ciudad']} en Google Ads")


def campana_existente(client, cid):
    nombre = C.CAMPANA["nombre"].replace("'", "\\'")
    filas = buscar(
        client,
        cid,
        "SELECT campaign.resource_name, campaign.status FROM campaign "
        f"WHERE campaign.name = '{nombre}' AND campaign.status != 'REMOVED'",
    )
    return filas[0].campaign if filas else None


def conversion_whatsapp(client, cid, validar):
    """Crea (si no existe) la conversión 'clic a WhatsApp' y guarda su etiqueta."""
    nombre = C.CONVERSION["nombre"]
    filas = buscar(
        client,
        cid,
        "SELECT conversion_action.resource_name, conversion_action.tag_snippets "
        f"FROM conversion_action WHERE conversion_action.name = '{nombre}' "
        "AND conversion_action.status != 'REMOVED'",
    )
    if not filas:
        op = client.get_type("ConversionActionOperation")
        ca = op.create
        ca.name = nombre
        ca.type_ = client.enums.ConversionActionTypeEnum.WEBPAGE
        ca.category = client.enums.ConversionActionCategoryEnum.CONTACT
        ca.status = client.enums.ConversionActionStatusEnum.ENABLED
        ca.counting_type = client.enums.ConversionActionCountingTypeEnum.ONE_PER_CLICK
        ca.value_settings.default_value = 0
        ca.value_settings.always_use_default_value = True
        ca.click_through_lookback_window_days = 30
        svc = client.get_service("ConversionActionService")
        r = svc.mutate_conversion_actions(customer_id=cid, operations=[op], validate_only=validar)
        if validar:
            print("Conversión de WhatsApp: validada (no creada)")
            return
        print(f"Conversión de WhatsApp creada: {r.results[0].resource_name}")
        filas = buscar(
            client,
            cid,
            "SELECT conversion_action.resource_name, conversion_action.tag_snippets "
            f"FROM conversion_action WHERE conversion_action.resource_name = '{r.results[0].resource_name}'",
        )
    else:
        print(f"Conversión de WhatsApp ya existía: {filas[0].conversion_action.resource_name}")
    html = client.enums.TrackingCodePageFormatEnum.HTML
    for s in filas[0].conversion_action.tag_snippets:
        if s.page_format == html:
            with open("etiqueta-conversion.html", "w", encoding="utf-8") as f:
                f.write("<!-- Etiqueta global -->\n" + s.global_site_tag + "\n\n")
                f.write("<!-- Fragmento de evento -->\n" + s.event_snippet + "\n")
            print("Etiqueta guardada en etiqueta-conversion.html (para instalarla en la página)")
            break


def operaciones(client, cid, geo):
    E = client.enums
    tmp = iter(range(-1, -1000, -1))
    ops = []

    def op():
        o = client.get_type("MutateOperation")
        ops.append(o)
        return o

    # Presupuesto
    budget_rn = f"customers/{cid}/campaignBudgets/{next(tmp)}"
    b = op().campaign_budget_operation.create
    b.resource_name = budget_rn
    b.name = C.CAMPANA["nombre"] + " | Presupuesto"
    b.amount_micros = C.CAMPANA["presupuesto_diario_cop"] * MICROS
    b.delivery_method = E.BudgetDeliveryMethodEnum.STANDARD
    b.explicitly_shared = False

    # Campaña (en pausa)
    camp_rn = f"customers/{cid}/campaigns/{next(tmp)}"
    c = op().campaign_operation.create
    c.resource_name = camp_rn
    c.name = C.CAMPANA["nombre"]
    c.status = E.CampaignStatusEnum.PAUSED
    c.advertising_channel_type = E.AdvertisingChannelTypeEnum.SEARCH
    c.campaign_budget = budget_rn
    c.target_spend.cpc_bid_ceiling_micros = C.CAMPANA["cpc_maximo_cop"] * MICROS
    c.network_settings.target_google_search = True
    c.network_settings.target_search_network = False
    c.network_settings.target_content_network = False
    c.network_settings.target_partner_search_network = False
    c.geo_target_type_setting.positive_geo_target_type = E.PositiveGeoTargetTypeEnum.PRESENCE
    c.contains_eu_political_advertising = (
        E.EuPoliticalAdvertisingStatusEnum.DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING
    )
    c.start_date_time = datetime.date.today().strftime("%Y-%m-%d 00:00:00")
    c.end_date_time = C.CAMPANA["fecha_fin"]

    # Ubicación (solo personas que están en la ciudad) e idioma
    cc = op().campaign_criterion_operation.create
    cc.campaign = camp_rn
    cc.location.geo_target_constant = geo
    cc = op().campaign_criterion_operation.create
    cc.campaign = camp_rn
    cc.language.language_constant = C.CAMPANA["idioma"]

    # Palabras negativas
    for neg in C.NEGATIVAS:
        cc = op().campaign_criterion_operation.create
        cc.campaign = camp_rn
        cc.negative = True
        cc.keyword.text = neg
        cc.keyword.match_type = E.KeywordMatchTypeEnum.BROAD

    # Grupos de anuncios, palabras clave y anuncios
    for g in C.GRUPOS:
        ag_rn = f"customers/{cid}/adGroups/{next(tmp)}"
        ag = op().ad_group_operation.create
        ag.resource_name = ag_rn
        ag.name = g["nombre"]
        ag.campaign = camp_rn
        ag.status = E.AdGroupStatusEnum.ENABLED
        ag.type_ = E.AdGroupTypeEnum.SEARCH_STANDARD

        for kw in g["palabras"]:
            k = op().ad_group_criterion_operation.create
            k.ad_group = ag_rn
            k.status = E.AdGroupCriterionStatusEnum.ENABLED
            k.keyword.text = kw
            k.keyword.match_type = E.KeywordMatchTypeEnum.PHRASE

        a = op().ad_group_ad_operation.create
        a.ad_group = ag_rn
        a.status = E.AdGroupAdStatusEnum.ENABLED
        a.ad.final_urls.append(C.URL_FINAL)
        rsa = a.ad.responsive_search_ad
        for t in g["titulos"] + C.TITULOS_COMUNES:
            h = client.get_type("AdTextAsset")
            h.text = t
            rsa.headlines.append(h)
        for t in [g["descripcion"]] + C.DESCRIPCIONES_COMUNES:
            d = client.get_type("AdTextAsset")
            d.text = t
            rsa.descriptions.append(d)
        rsa.path1, rsa.path2 = g["ruta"]

    # Extensiones
    def recurso(tipo_campo):
        rn = f"customers/{cid}/assets/{next(tmp)}"
        asset = op().asset_operation.create
        asset.resource_name = rn
        ca = op().campaign_asset_operation.create
        ca.campaign = camp_rn
        ca.asset = rn
        ca.field_type = tipo_campo
        return asset

    for texto, l1, l2, ancla in C.SITELINKS:
        s = recurso(E.AssetFieldTypeEnum.SITELINK)
        s.final_urls.append(C.URL_FINAL + ancla)
        s.sitelink_asset.link_text = texto
        s.sitelink_asset.description1 = l1
        s.sitelink_asset.description2 = l2
    for t in C.TEXTOS_DESTACADOS:
        recurso(E.AssetFieldTypeEnum.CALLOUT).callout_asset.callout_text = t
    sn = recurso(E.AssetFieldTypeEnum.STRUCTURED_SNIPPET).structured_snippet_asset
    sn.header = C.FRAGMENTO[0]
    sn.values.extend(C.FRAGMENTO[1])
    call = recurso(E.AssetFieldTypeEnum.CALL).call_asset
    call.country_code, call.phone_number = C.TELEFONO

    return ops


def activar(client, cid):
    camp = campana_existente(client, cid)
    if not camp:
        sys.exit("No encontré la campaña. Créala primero.")
    from google.api_core import protobuf_helpers

    op = client.get_type("CampaignOperation")
    op.update.resource_name = camp.resource_name
    op.update.status = client.enums.CampaignStatusEnum.ENABLED
    client.copy_from(op.update_mask, protobuf_helpers.field_mask(None, op.update._pb))
    client.get_service("CampaignService").mutate_campaigns(customer_id=cid, operations=[op])
    print("Campaña ACTIVADA. Ya puede empezar a gastar presupuesto.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--validar", action="store_true", help="solo revisar con Google, sin crear nada")
    p.add_argument("--activar", action="store_true", help="activar la campaña ya creada")
    args = p.parse_args()

    revisar_textos()
    client, cid = cliente()
    if args.activar:
        return activar(client, cid)

    if campana_existente(client, cid):
        sys.exit(f"La campaña '{C.CAMPANA['nombre']}' ya existe. No creo otra.")

    conversion_whatsapp(client, cid, args.validar)
    ops = operaciones(client, cid, geo_ciudad(client))
    r = client.get_service("GoogleAdsService").mutate(
        customer_id=cid, mutate_operations=ops, validate_only=args.validar
    )
    if args.validar:
        print(f"Validación correcta: {len(ops)} operaciones listas. No se creó nada.")
    else:
        print(f"Listo: {len(r.mutate_operation_responses)} elementos creados. La campaña quedó EN PAUSA.")


if __name__ == "__main__":
    from google.ads.googleads.errors import GoogleAdsException

    try:
        main()
    except GoogleAdsException as ex:
        print(f"Google Ads rechazó la solicitud (id {ex.request_id}):")
        for e in ex.failure.errors:
            campo = ".".join(x.field_name for x in e.location.field_path_elements)
            print(f"  - {e.message} {('[' + campo + ']') if campo else ''}")
        sys.exit(1)
