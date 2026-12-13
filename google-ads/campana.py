"""Contenido de la campaña de Google Ads "Navidad 2026" de Colstorage.

Aquí solo hay datos (textos, palabras clave, presupuesto). El script que los
sube a Google Ads es crear_campana.py.
"""

URL_FINAL = "https://instashops.github.io/promocion-colstorage/"

CAMPANA = {
    "nombre": "Colstorage | Navidad 2026 | Búsqueda Bogotá",
    # Pesos colombianos por día. Google puede gastar hasta 2 veces esto en un
    # día puntual, pero en el mes no pasa de 30,4 veces el valor diario.
    "presupuesto_diario_cop": 50_000,
    # Tope de lo que se paga por clic con la estrategia "Maximizar clics".
    "cpc_maximo_cop": 3_000,
    "fecha_fin": "2026-12-31 23:59:59",
    "ciudad": "Bogotá",
    "pais": "CO",
    "idioma": "languageConstants/1003",  # español
}

# Títulos que comparten todos los grupos (máx. 30 caracteres cada uno).
TITULOS_COMUNES = [
    "Primer Mes Gratis en Navidad",
    "Mini Bodegas en Bogotá",
    "Bodegas de 1 a 40 m³",
    "Tu Propio Candado",
    "Seguridad 24/7",
    "Sedes en Héroes y Pasadena",
    "Escríbenos por WhatsApp",
    "Promo Hasta el 31 de Dic.",
    "Paga Solo el Espacio que Usas",
    "Bodega Independiente",
    "Recupera Espacio en Casa",
    "Colstorage Mini Bodegas",
]

# Descripciones comunes (máx. 90 caracteres cada una).
DESCRIPCIONES_COMUNES = [
    "Mini bodegas independientes de 1 a 40 m³ en Bogotá. Primer mes gratis hasta el 31 de dic.",
    "Tu candado, tu llave y seguridad 24/7. Escríbenos por WhatsApp y te ayudamos a elegir.",
    "Sedes en Héroes (Calle 77) y Pasadena (Cra 46). Para contratos nuevos, según condiciones.",
]

GRUPOS = [
    {
        "nombre": "Bodegas Bogotá",
        "titulos": ["Alquiler de Bodegas Bogotá", "Mini Bodegas desde 1 m³", "Arrienda tu Mini Bodega"],
        "descripcion": "Alquila una mini bodega segura en Bogotá. Pagas solo por los metros que necesitas.",
        "ruta": ("mini-bodegas", "navidad"),
        "palabras": [
            "bodegas bogota",
            "alquiler de bodegas bogota",
            "arriendo de bodegas pequeñas bogota",
            "mini bodegas bogota",
            "minibodegas bogota",
            "minibodegas",
            "bodegas pequeñas bogota",
            "self storage bogota",
            "bodegas de almacenamiento bogota",
            "alquiler de minibodegas",
        ],
    },
    {
        "nombre": "Guardar muebles y cajas",
        "titulos": ["Guarda Muebles y Cajas", "Ideal para Trasteos", "¿Remodelas? Guarda tus Cosas"],
        "descripcion": "Trasteo, remodelación o casa llena: guarda muebles y cajas el tiempo que necesites.",
        "ruta": ("guardar", "muebles"),
        "palabras": [
            "donde guardar muebles bogota",
            "guardar muebles bogota",
            "almacenamiento de muebles bogota",
            "bodega para guardar cosas",
            "bodega para guardar muebles",
            "deposito para muebles bogota",
            "guardar cosas por trasteo",
            "bodega para trasteo",
        ],
    },
    {
        "nombre": "Bodega para negocio",
        "titulos": ["Bodega para tu Inventario", "Espacio para tu Negocio", "Sin Pagar una Bodega Grande"],
        "descripcion": "Inventario, archivo o equipos fuera del local. Más espacio sin pagar una bodega grande.",
        "ruta": ("bodegas", "negocio"),
        "palabras": [
            "bodega para inventario bogota",
            "bodega para negocio bogota",
            "almacenamiento de mercancia bogota",
            "bodega para archivo bogota",
            "bodega pequeña para emprendimiento",
            "bodega para ecommerce bogota",
        ],
    },
    {
        "nombre": "Bodegas en el norte",
        "titulos": ["Bodegas en el Norte de Bogotá", "Sedes Calle 77 y Cra 46", "Una Sede Cerca de Ti"],
        "descripcion": "Dos sedes en el norte de Bogotá: Héroes y Pasadena. Te decimos cuál te queda mejor.",
        "ruta": ("bodegas", "norte"),
        "palabras": [
            "bodegas norte de bogota",
            "minibodegas norte bogota",
            "bodegas suba",
            "bodegas pasadena",
            "bodegas chapinero",
            "bodegas barrios unidos",
            "bodegas cerca de mi",
        ],
    },
]

# Palabras negativas para toda la campaña (concordancia amplia).
NEGATIVAS = [
    "empleo", "empleos", "trabajo", "vacantes", "auxiliar", "bodeguero",
    "venta", "compra", "comprar", "vendo", "precio por metro cuadrado",
    "vinos", "vino", "licores", "licorera",
    "industrial", "industriales", "parque industrial", "zona franca",
    "logistica", "operador logistico", "contenedor", "contenedores",
    "refrigerada", "frigorifica",
    "estanteria", "estantes", "rimax", "plastica", "prefabricada",
    "curso", "pdf", "que es", "definicion", "minecraft", "juego",
    "medellin", "cali", "barranquilla", "cartagena", "bucaramanga",
    "funza", "mosquera", "siberia", "cota",
]

# Extensiones (recursos) de la campaña.
SITELINKS = [
    # (texto máx. 25, línea 1 máx. 35, línea 2 máx. 35, ancla de la página)
    ("Tamaños de 1 a 40 m³", "Desde lo que sobra en casa", "Hasta el inventario del negocio", "#tamanos"),
    ("Seguridad 24/7", "Bodega independiente", "Solo tú tienes la llave", "#seguridad"),
    ("Cómo funciona", "Tres pasos y listo", "Empieza por WhatsApp", "#pasos"),
    ("Nuestras sedes", "Héroes: Calle 77 # 20B-19", "Pasadena: Cra 46 # 104C-10", "#bogota"),
]
TEXTOS_DESTACADOS = [  # máx. 25
    "Primer mes gratis",
    "Seguridad 24/7",
    "Tu propio candado",
    "Desde 1 m³",
    "2 sedes en Bogotá",
    "Atención por WhatsApp",
]
FRAGMENTO = ("Tipos", ["Hogar", "Trasteos", "Remodelaciones", "Negocios", "Archivo"])
TELEFONO = ("CO", "3182826640")

CONVERSION = {
    "nombre": "Clic a WhatsApp - Promo Navidad",
}
