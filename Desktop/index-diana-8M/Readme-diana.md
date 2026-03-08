# README — Arquitectas del Ciberespacio

**Proyecto:** Arquitectas del Ciberespacio

**Tipo de proyecto:** Web informativa / divulgación tecnológica

**Año:** 2026

**Centro:** CIFO La Violeta

**Realizado por:** Tem WebMasters

**Equipo (orden alfabético):** Antón, Arnau, Diana, Franco, Mary, Rocio

---

## 1. Descripción del proyecto

**Arquitectas del Ciberespacio** es una web dedicada a visibilizar el papel de la mujer en la historia y actualidad de la programación.

El diseño sigue principios de:

* Diseño **UX/UI centrado en el usuario**
* **Accesibilidad y legibilidad**
* **Semántica HTML correcta**
* **Arquitectura clara y escalable**
* **Responsive design (Mobile First)**

La interfaz combina una estética contemporánea con referencias al ámbito tecnológico y editorial.

---

## 2. Estructura de la web

El sitio está compuesto por  **6 páginas HTML** :

* `index.html` → Página principal
* `mujeres.html` → Programadoras destacadas
* `articulos.html` → Artículos de divulgación
* `noticias.html` → Noticias tecnológicas
* `manifiesto.html` → Declaración de principios del proyecto
* `politica-privacidad.html` → Política de privacidad

---

## 3. Estructura semántica común

Todas las páginas comparten una estructura HTML clara y semántica:

<pre class="overflow-visible! px-0!" data-start="1433" data-end="1506"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼ5 ͼj"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span class="ͼg"><nav></nav></span><br/><span class="ͼg"><header></header></span><br/><span class="ͼg"><main></main></span><br/><span class="ͼg"><footer></footer></span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div><div class="flex w-full justify-end px-3 mt-1" data-code-block-feedback-row="true"><button class="btn relative group-focus-within/dialog:focus-visible:[outline-width:1.5px] group-focus-within/dialog:focus-visible:[outline-offset:2.5px] group-focus-within/dialog:focus-visible:[outline-style:solid] group-focus-within/dialog:focus-visible:[outline-color:var(--text-primary)] btn-ghost text-token-text-tertiary hover:text-token-text-secondary -me-4 border-0 font-sans hover:bg-transparent! active:bg-transparent!" aria-label="What is this?" type="button" id="radix-_r_iv_" aria-haspopup="menu" aria-expanded="false" data-state="closed"><div class="flex items-center justify-center items-center">What is this?<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" aria-hidden="true" class="icon ms-1"><use href="/cdn/assets/sprites-core-ni7q5mnh.svg#f5bdae" fill="currentColor"></use></svg></div></button></div></div></div></pre>

### Navegación

Contiene el menú principal del sitio, siempre visible y accesible.

### Header

Área hero con:

* título principal
* subtítulo descriptivo
* imagen contextual

### Main

Contiene el contenido principal, organizado en secciones y artículos según el tipo de información.

### Footer

Zona informativa con:

* enlaces secundarios
* redes sociales
* contacto
* suscripción a newsletter
* copyright

---

## 4. Sistema tipográfico

Se utilizan  **tipografías modernas y legibles** , optimizadas para lectura en pantalla.

| Tipografía             | Uso                         | Características                             |
| ----------------------- | --------------------------- | -------------------------------------------- |
| **Inter**         | Texto principal             | Alta legibilidad, optimizada para interfaces |
| **Poppins**       | Títulos de sección        | Moderna, geométrica, jerarquía visual      |
| **Space Grotesk** | Hero / títulos principales | Estética tecnológica y contemporánea      |
| **Source Sans 3** | Contenido editorial         | Lectura prolongada, clara y neutral          |

### Jerarquía tipográfica

Se utiliza escala fluida con `clamp()` para mejorar adaptabilidad:

<pre class="overflow-visible! px-0!" data-start="2558" data-end="2694"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼ5 ͼj"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span class="ͼg">h1</span><span></span><span class="ͼg">→</span><span></span><span class="ͼd">clamp</span><span>(2</span><span class="ͼg">rem</span><span>, 6</span><span class="ͼg">vw</span><span>, 3.5</span><span class="ͼd">rem</span><span>)</span><br/><span class="ͼg">h2</span><span></span><span class="ͼg">→</span><span></span><span class="ͼd">clamp</span><span>(1.6</span><span class="ͼd">rem</span><span>, 3</span><span class="ͼg">vw</span><span>, 2.2</span><span class="ͼd">rem</span><span>)</span><br/><span class="ͼg">h3</span><span></span><span class="ͼg">→</span><span></span><span class="ͼd">clamp</span><span>(1.2</span><span class="ͼd">rem</span><span>, 2</span><span class="ͼg">vw</span><span>, 1.6</span><span class="ͼd">rem</span><span>)</span><br/><span class="ͼg">p</span><span></span><span class="ͼg">→</span><span></span><span class="ͼd">clamp</span><span>(1</span><span class="ͼg">rem</span><span>, 1.2</span><span class="ͼd">vw</span><span>, 1.1</span><span class="ͼd">rem</span><span>)</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

---

## 5. Sistema de color

Se plantean  **dos líneas visuales complementarias** :

### Línea 1 — Estética tecnológica (Neon UI)

* Fondo base: `#0f2027`
* Gradiente: `#0f2027 → #203a43 → #2c5364`
* Acento neón: `#39FF88` (títulos, botones, hover, indicadores)

### Línea 2 — Estética orgánica / étnica

* Terracota: `#C46A4B`
* Arena: `#EAD9C6`
* Verde bosque: `#355E3B`
* Ocre: `#C89B3C`

Uso: secciones editoriales, artículos y manifiesto.

---

## 6. Principios UX/UI

* **Mobile First:** diseño adaptativo para móviles, tablet y desktop.
* **Responsive:** uso de `flexbox`, `grid`, `clamp()` y media queries.
* **Accesibilidad:** contraste adecuado, tipografía legible y navegación clara.
* **Microinteracciones:** hover en cards, transiciones suaves, jerarquía visual clara.

---

## 7. Componentes principales

* **Hero:** Título + subtítulo + imagen representativa.
* **Cards:** Para programadoras, artículos y noticias (imagen + título + descripción + hover).
* **Navegación:** Menú simple y coherente en todas las páginas.
* **Footer:** Información secundaria, redes, contacto, newsletter.

---

## 8. Herramientas utilizadas

* **Figma:** Diseño y prototipado de interfaz, selección de tipografías y colores.
* **HTML5:** Estructura semántica de todas las páginas.
* **CSS3:** Estilos, responsive design, gradientes, colores neón y glass effect.
* **ChatGPT:** Soporte en generación de código CSS, optimización de estructura y buenas prácticas.

---

## 9. Buenas prácticas implementadas

* HTML semántico y limpio
* CSS modular y escalable
* Diseño responsive y adaptable a cualquier pantalla
* Sistema visual consistente y profesional
* UX/UI centrado en el usuario

---

## 10. Objetivo del diseño

Crear una experiencia digital que:

* Visibilice referentes femeninos en tecnología
* Comunique con claridad y atractivo visual
* Mantenga identidad moderna y tecnológica
* Combine estética tecnológica y orgánica


# Guía rápida de estilo — Arquitectas del Ciberespacio

## 1. Tipografías y jerarquía

| Elemento     | Fuente                  | Tamaño                  | Uso                            |
| ------------ | ----------------------- | ------------------------ | ------------------------------ |
| H1 Hero      | **Space Grotesk** | 2rem – 3.5rem (clamp)   | Título principal en el hero   |
| H2 Secciones | **Poppins**       | 1.6rem – 2.2rem (clamp) | Subtítulos de sección        |
| H3 Cards     | **Inter**         | 1.2rem – 1.6rem (clamp) | Nombres o subtítulos en cards |
| Texto normal | **Source Sans 3** | 1rem – 1.1rem (clamp)   | Párrafos y descripciones      |

**Notas de estilo tipográfico:**

* Escala fluida usando `clamp()` para adaptar tamaños a pantalla.
* Peso de fuente: H1 → 700, H2/H3 → 500, párrafo → 400.
* Interletraje y espaciado uniforme para buena legibilidad.

---

## 2. Paleta de colores

### Línea tecnológica (Neon UI)

| Elemento             | Color                             |
| -------------------- | --------------------------------- |
| Fondo hero           | `#0f2027`                       |
| Gradiente hero       | `#0f2027 → #203a43 → #2c5364` |
| Acentos y destacados | `#39FF88`(neón)                |

### Línea orgánica / étnica

| Elemento     | Color       |
| ------------ | ----------- |
| Terracota    | `#C46A4B` |
| Arena        | `#EAD9C6` |
| Verde bosque | `#355E3B` |
| Ocre         | `#C89B3C` |

**Uso de colores:**

* Neon para títulos, botones y elementos interactivos.
* Orgánicos para secciones de contenido editorial y manifiesto.
* Gradientes suaves en fondos y overlays para profundidad visual.

---

## 3. Componentes principales

### Hero

* Título + subtítulo centrados en móvil, alineados a la izquierda en desktop.
* Imagen contextual a la derecha en desktop, debajo del texto en móvil.
* Fondo con gradiente o color sólido según línea estética.

### Cards (Programadoras / Artículos)

* Layout Mobile First → columna; Desktop → filas o grid.
* Imagen arriba, título y descripción abajo.
* Hover: ligero resplandor neón para tarjetas destacadas.

### Botones

* Bordes redondeados, relleno sólido con color de acento.
* Hover: efecto glow o cambio de color neón.
* Texto contrastado para accesibilidad.

### Footer

* Grid para múltiples columnas en desktop, stack en móvil.
* Información de contacto, links y newsletter accesible.
* Iconos de redes con color de acento neón al hover.

---

## 4. Responsive Design

* Mobile First: diseño optimizado para móviles, luego tablet y desktop.
* Uso de  **flexbox** ,  **grid** , **clamp()** y media queries para adaptabilidad.
* Hero y cards escalables con proporción de imagen controlada (`aspect-ratio`).
* Tipografía fluida, adaptable a cualquier resolución.

---

## 5. Microinteracciones

* Hover en tarjetas y botones con cambios de color/acento.
* Animaciones de entrada de texto en hero (`aparecer` con translateX).
* Transiciones suaves para enlaces, botones y tarjetas.

---

## 6. Recomendaciones de implementación

* Mantener consistencia de tipografía y colores entre páginas.
* Usar HTML semántico en todas las versiones.
* Preparar estructura para futura internacionalización.
* Priorizar legibilidad y contraste para accesibilidad.

---

## 11. Idiomas / Internacionalización (i18n)

Se plantea que la web  **pueda estar disponible en varios idiomas** , para ampliar su accesibilidad y alcance internacional.

* **Objetivo:** ofrecer versiones en  **español, inglés y otros idiomas relevantes** .
* **Implementación prevista:**
  * Crear carpetas o subdominios por idioma (`/es/`, `/en/`)
  * Mantener la misma estructura HTML semántica en todas las versiones
  * Traducir textos de manera profesional para asegurar coherencia y legibilidad
  * Mantener consistencia de estilos, colores y tipografías en todas las versiones

**Nota:** inicialmente la web se publicará  **solo en español** , pero la arquitectura permite  **futura expansión multilingüe sin reestructurar el proyecto** .

---

## 12. Créditos del proyecto

**Realizado por:** Tem WebMasters

**Equipo (orden alfabético):** Antón, Arnau, Diana, Franco, Mary, Rocio

**Centro:** CIFO La Violeta

**Año:** 2026
