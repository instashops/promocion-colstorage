# Promoción Colstorage

Landing en español para mini bodegas en Bogotá. Oferta: **primer mes gratis** para nuevos contratos, sujeta a disponibilidad y condiciones.

## Archivos

- `index.html`: todo el contenido y los textos de la página.
- `assets/styles.css`: diseño y colores. Los colores de la campaña están al inicio, en `:root`.
- `assets/main.js`: solo la animación al hacer scroll. Sin JavaScript la página se ve completa.
- `assets/`: imágenes, logo y favicon.

No hay paso de compilación: se edita el HTML o el CSS y se publica tal cual.

## Cambiar de campaña

1. Textos: buscar "Navidad" y "31 de diciembre" en `index.html` y reemplazarlos.
2. Colores: cambiar las variables de `:root` en `assets/styles.css`.
3. Adornos navideños (bolas, acebo, regalo, árbol): están dibujados como SVG al inicio de `index.html` (`x-bauble`, `x-holly`, `x-gift`, `x-tree`) y las luces y la nieve en `styles.css` (`.lights`, `.snow`). Para otra campaña se pueden quitar del HTML sin afectar el resto.
4. Mensaje de WhatsApp: está en el parámetro `text=` de los enlaces `wa.me` (codificado para URL).

## Publicación estática

`index.html` y la carpeta `assets/` son la versión de producción, lista para un alojamiento estático. Mantener ambos juntos.

- La vista previa al compartir en WhatsApp y redes usa la dirección completa definida en `og:url` y `og:image` de `index.html`. Hoy apunta a `https://instashops.github.io/promocion-colstorage/`; si la página se publica en otro dominio, hay que cambiar esas URLs (y la del bloque `application/ld+json`).
- No requiere servidor de API, base de datos ni claves.
- Las imágenes ilustrativas de bodegas, mudanza y candado fueron generadas; no son fotografías de las sedes.

El código está subido al repositorio. Esto no habilita automáticamente GitHub Pages ni cambia un dominio.
