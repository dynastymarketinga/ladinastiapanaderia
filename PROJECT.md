# La Dinastía Panadería — Brief de Proyecto

> Landing page de conversión masiva, mobile-first, estilo agencia premium (referencia: Amanecer Coffee Experience). Lista para Vercel y migración a WordPress + Elementor.

---

## Rol del agente

Actuar como **Diseñador UI/UX Senior** y **Desarrollador Frontend** con mentalidad de **agencia creativa premium**.

**Objetivo:** codificar una landing de impacto comercial real para **La Dinastía Panadería**, inspirada en la estructura de interfaz de [Amanecer Coffee Experience — Locations](https://amanecercoffeexperience.com/locations).

**Referencia visual:** bloques sólidos full-width, contrastes agresivos, iconografía geométrica en círculos blancos, pastillas de conversión con peso visual — **no** plantillas genéricas de IA.

---

## Anti-patrones — PROHIBIDO

| ❌ No usar | Por qué |
|-----------|---------|
| Glassmorphism (`backdrop-filter`, fondos translúcidos) | Cliché de template IA |
| Cajitas flotantes con `border-radius` + sombras suaves | Aspecto “diseño automatizado” |
| Gradientes decorativos sin función | Ruido visual, no conversión |
| Tailwind, React, Vue, bundlers JS | Restricción de entrega |
| Animaciones `glossReflection` / brillos artificiales | Estética plástica de IA descartada |
| `translateY(-2px)` como único feedback | Sustituir por `scale(1.05)` táctil |

---

## Contexto de entrega

| Aspecto | Detalle |
|--------|---------|
| **Deploy inicial** | Vercel — `index.html` único, CSS en un `<style>` |
| **Migración futura** | Copiar/pegar en widget HTML de Elementor |
| **Prioridad #1** | Conversión — CTAs claros, bloques de alto contraste |
| **Prioridad #2** | Core Web Vitals (LCP bajo, hero sin bitmap) |
| **Prioridad #3** | Feedback táctil instantáneo (`:active` / `:hover` 0.2s) |

---

## Paquete de diseño fuente (CorelDRAW) — solo lectura

```
/
├── color/docPalette.xml      # Paleta CMYK/RGB oficial
├── styles/document.cdss      # Bodoni Bd BT + Arial
├── META-INF/textinfo.xml     # Textos literales de marca
├── META-INF/metadata.xml     # Metadatos CorelDRAW 26
├── previews/                 # thumbnail.png, page1.png
├── content/, font/, embed/   # Binarios .cdr — no editar
```

| Metadato | Valor |
|----------|-------|
| Herramienta | CorelDRAW 26 (build 101) |
| Fuentes marca | **Bodoni Bd BT** (display), **Arial** (UI) |
| Idioma | Español |

---

## Paleta y tipografía (estilo Amanecer + marca Dinastía)

### Colores

| Token CSS | HEX | Uso |
|-----------|-----|-----|
| `--color-burgundy` | `#7A1C24` | Hero, identidad, pastillas CTA, iconos en círculos |
| `--color-black` | `#000000` | Bloque circuito de conversión (full-width) |
| `--color-white` | `#FFFFFF` | Texto sobre vinotinto/negro, mitad inferior bienvenida, círculos icono |
| `--color-cream` | `#FFF9F3` | Acentos suaves, papel producto (Corel: R255 G255 B243) |
| `--color-burgundy-text` | `#7A1C24` | Texto sobre blanco (bienvenida inferior) |
| `--color-burgundy-deep` | `#600005` | Acentos Corel (C31 M100 Y96 K46) — opcional en Reels |

> `#7A1C24` = identidad Instagram/empaques. `#000000` = sección conversión (patrón Amanecer).

### Tipografías

| Rol | Web | CorelDRAW |
|-----|-----|-----------|
| Títulos, logo, frase horno | **Playfair Display** 700–900 | Bodoni Bd BT |
| UI, pastillas, subtítulo | **DM Sans** 500–600 | Arial |

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@700;900&display=swap" rel="stylesheet">
```

### CSS variables (copiar al `<style>`)

```css
:root {
  --color-burgundy: #7A1C24;
  --color-black: #000000;
  --color-white: #FFFFFF;
  --color-cream: #FFF9F3;
  --color-burgundy-deep: #600005;
  --radius-pill: 9999px;
  --radius-circle: 50%;
  --transition-tap: 0.2s ease;
  --shadow-pill: 0 6px 20px rgba(0, 0, 0, 0.45);
  --font-display: "Playfair Display", "Libre Bodoni", serif;
  --font-ui: "DM Sans", Arial, sans-serif;
}
```

---

## Contenido textual oficial

### CorelDRAW (`META-INF/textinfo.xml`) — no alterar

| Clave | Texto exacto |
|-------|--------------|
| `brand.line1` | `PANADERIA` |
| `brand.line2` | `LA DINASTIA` |
| `delivery.phone` | `0424-5475323` |
| `social.handle` | `@ladinastiapanaderia` |

### Brief creativo — no alterar

| Clave | Texto exacto |
|-------|--------------|
| `hero.line1` | `RECIÉN SALIDO DEL HORNO,` |
| `hero.line2` | `NO IMPORTA LA HORA QUE LEAS ESTO` |

### Logo en pantalla

- Texto plano centrado (sin tarjeta flotante): `PANADERÍA` + `LA DINASTÍA` (o `PANADERIA` / `LA DINASTIA` según Corel)
- **5 estrellas** horizontales debajo
- Handle: `@ladinastiapanaderia`

---

## Datos de negocio y enlaces

| Campo | Valor | Verificado |
|-------|-------|------------|
| Instagram | [@ladinastiapanaderia](https://www.instagram.com/ladinastiapanaderia/) | ✅ |
| Delivery WhatsApp | [wa.me/584245475323](https://wa.me/584245475323) — `+58 424-5475323` | ✅ textinfo.xml |
| Ubicación (referencia) | Juan Benito Blanco 730, Montevideo | ⚠️ confirmar con cliente |
| Menú / Tortas / Promos | Pendiente | ❌ |

```text
UBICACION:   https://maps.google.com/?q=Juan+Benito+Blanco+730+Montevideo
DELIVERY:    https://wa.me/584245475323
MENU:        [PENDIENTE]
TORTAS:      [PENDIENTE]
PROMOCIONES: [PENDIENTE]
INSTAGRAM:   https://www.instagram.com/ladinastiapanaderia/
REELS:       https://www.instagram.com/ladinastiapanaderia/reels/
```

---

## Arquitectura de contenido (scroll vertical)

### 1. Hero — Identidad (`<header>`)

- **Fondo:** vinotinto sólido `#7A1C24`, **full-width**, sin imagen (LCP = texto)
- **Contenido centrado:** logo tipográfico + 5 estrellas + `@ladinastiapanaderia`
- **Sin** cajas flotantes, bordes decorativos ni glassmorphism
- `<h1>` semántico (visible u oculto con `.sr-only`)

### 2. Bienvenida — Composición dual continua (`<section id="bienvenida">`)

Contenedor **único**, dos mitades **pegadas** (sin gap flotante):

| Mitad | Fondo | Texto | Tipografía |
|-------|-------|-------|------------|
| Superior | `#7A1C24` | `RECIÉN SALIDO DEL HORNO,` | Playfair Display, grande, blanco |
| Inferior | `#FFFFFF` | `NO IMPORTA LA HORA QUE LEAS ESTO` | DM Sans, vinotinto, `letter-spacing` amplio |

Mobile: apilado vertical. Desktop: puede mantenerse apilado (mobile-first) o 50/50.

### 3. Circuito de conversión — Estilo Amanecer (`<section>` + `<nav>`)

- **Fondo:** negro puro `#000000`, **bloque full-width**
- **Patrón:** grilla/flex de ítems de conversión (como locaciones Amanecer):

```
[Círculo blanco + icono vinotinto]
[Pastilla vinotinto con label blanco]
```

| # | Label pastilla | Destino |
|---|----------------|---------|
| 1 | Ubicación | Google Maps |
| 2 | Delivery | WhatsApp `+58 424-5475323` |
| 3 | Menú | Carta (pendiente) |
| 4 | Catálogo de Tortas | Pastelería (pendiente) |
| 5 | Promociones | Ofertas (pendiente) |

**Especificación CSS del componente:**

```css
/* Círculo icono — patrón Amanecer */
.cta-circle {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: var(--color-white);
  display: flex;
  align-items: center;
  justify-content: center;
}
.cta-circle svg { fill: var(--color-burgundy); width: 32px; height: 32px; }

/* Pastilla sólida debajo */
.cta-pill {
  display: inline-block;
  margin-top: 0.75rem;
  padding: 0.65rem 1.25rem;
  background: var(--color-burgundy);
  color: var(--color-white);
  border-radius: var(--radius-pill);
  font-family: var(--font-ui);
  font-weight: 600;
  font-size: 0.85rem;
  box-shadow: var(--shadow-pill);
  transition: transform var(--transition-tap);
}
.cta-item:hover .cta-pill,
.cta-item:active .cta-pill,
.cta-item:focus-visible .cta-pill {
  transform: scale(1.05);
}
```

- Mobile: 1 columna o 2×3 grid compacto
- Desktop: 5 columnas en fila
- Cada ítem: `<a class="cta-item">` con `aria-label` en español

### 4. Social Media — Reels (`<section id="social">`)

- Fondo oscuro (`#000000` o `#600005`)
- Grid 3 columnas, aspecto app nativa, bordes limpios (sin glass)
- Enlaces a `/reels/` o embed futuro
- Título + `@ladinastiapanaderia`

### 5. Cierre — Producto (`<section id="producto">` + `<footer>`)

- Imagen **full-width:** `assets/images/pan-de-jamon-hero.png`
- Pan de jamón partido, papel parafinado con logo
- `loading="lazy"`, `width`/`height` explícitos
- Footer: contacto, copyright

---

## Requisitos técnicos

### Stack

- HTML5 semántico + CSS3 en **un único** `<style>` dentro de `index.html`
- Cero Tailwind, cero JS salvo necesidad extrema
- Google Fonts: única dependencia externa permitida

### Interactividad táctil

```css
transition: transform 0.2s ease;
/* hover, active, focus-visible */
transform: scale(1.05);
```

### SEO (`<head>`)

- `lang="es"`, `<title>`, meta description
- Open Graph + Twitter Card con **URLs absolutas** en producción
- `og:image` → URL absoluta de `assets/images/pan-de-jamon-hero.png`

### Accesibilidad

- Contraste WCAG AA (blanco sobre `#7A1C24` y sobre `#000000`)
- `aria-label` en cada CTA
- `:focus-visible` con outline blanco o crema de 2–3px
- `alt` descriptivo en imagen producto

### Portabilidad Elementor

- Todo el HTML + CSS copiable en un widget HTML
- Sin rutas que dependan del build; assets con ruta relativa o absoluta según deploy

---

## Estructura de archivos

```
/
├── index.html              # ENTREGABLE único
├── PROJECT.md
├── assets/images/
│   ├── pan-de-jamon-hero.png
│   └── og-share.jpg
├── color/, styles/, META-INF/, content/   # CorelDRAW — no editar
└── .cursor/rules/
```

---

## Checklist de entrega

- [ ] Bloques full-width sólidos (vinotinto / negro / blanco) — sin glassmorphism
- [ ] Hero: logo plano + estrellas + handle IG
- [ ] Bienvenida: mitad vinotinto + mitad blanca continuas
- [ ] Circuito Amanecer: círculos blancos + pastillas vinotinto × 5 en orden
- [ ] Feedback `scale(1.05)` en 0.2s
- [ ] Reels: bloque oscuro, grid limpio
- [ ] Pan de jamón full-width al cierre
- [ ] WhatsApp `wa.me/584245475323` operativo
- [ ] Meta + OG con URLs absolutas en Vercel
- [ ] CSS en un solo `<style>` — copiable a Elementor

---

## Referencia de diseño

| Fuente | Qué tomar |
|--------|-----------|
| **Amanecer Coffee** (locations) | Bloques planos, círculos blancos + iconos, pastillas con sombra pesada |
| **CorelDRAW** (`@color`, `textinfo.xml`) | Colores, textos literales, Bodoni → Playfair |
| **Instagram** `@ladinastiapanaderia` | Tono, productos, fotografía de cierre |

---

*Última actualización: junio 2026 — rediseño dirección Amanecer (anti-template IA)*
