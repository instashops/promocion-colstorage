# Campaña de Google Ads – Navidad 2026

Crea por la API de Google Ads la campaña de búsqueda de la promo de Navidad
(primer mes gratis hasta el 31 de diciembre de 2026). La campaña se crea **en pausa**;
no gasta nada hasta que alguien la activa.

- `campana.py`: textos, palabras clave, negativas, presupuesto y extensiones. Edita aquí.
- `crear_campana.py`: sube todo a Google Ads en una sola operación (todo o nada).

## Qué crea

- Campaña de Búsqueda "Colstorage | Navidad 2026 | Búsqueda Bogotá", solo red de búsqueda de Google,
  personas que están en Bogotá, idioma español, del día en que se crea al 31/12/2026.
- Presupuesto de COP 50.000 al día con "Maximizar clics" y tope de COP 3.000 por clic.
- 4 grupos de anuncios (bodegas Bogotá, guardar muebles, negocio, norte de Bogotá) con
  palabras clave en concordancia de frase y un anuncio adaptable cada uno (15 títulos, 4 descripciones).
- 47 palabras negativas, 4 enlaces de sitio, 6 textos destacados, un fragmento estructurado y el teléfono.
- La conversión "Clic a WhatsApp - Promo Navidad" y su etiqueta en `etiqueta-conversion.html`.

## Credenciales (variables de entorno)

| Variable | Qué es |
| --- | --- |
| `GOOGLE_ADS_DEVELOPER_TOKEN` | Token de desarrollador (Centro de API de la cuenta de administrador) |
| `GOOGLE_ADS_CLIENT_ID` | ID de cliente OAuth de Google Cloud |
| `GOOGLE_ADS_CLIENT_SECRET` | Secreto de ese cliente OAuth |
| `GOOGLE_ADS_REFRESH_TOKEN` | Token de actualización (OAuth Playground) |
| `GOOGLE_ADS_CUSTOMER_ID` | ID de la cuenta de Google Ads donde va la campaña (10 dígitos) |
| `GOOGLE_ADS_LOGIN_CUSTOMER_ID` | ID de la cuenta de administrador (MCC), si se entra por ella |

## Uso

```bash
pip install -r requirements.txt
python crear_campana.py --validar   # Google revisa todo, no crea nada
python crear_campana.py             # crea la campaña en pausa
python crear_campana.py --activar   # la activa (empieza a gastar)
```

Si la campaña ya existe con ese nombre, el script no crea otra.
