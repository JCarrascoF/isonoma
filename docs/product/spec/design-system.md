---
status: in-progress
owner: JCarrascoF
---

# Isonoma — Spec de Design System y Coherencia UI/UX

> **Relación con [`docs/product/functional.md`](../functional.md) y [`docs/product/technical.md`](../technical.md):**
> esta spec define el contrato de tokens visuales, tipografía editorial cívica,
> revelación progresiva, bilingüismo (`EN | ES`) y accesibilidad para el visor
> ciudadano y futuras interfaces web de Isonoma.
>
> **Fuente de verdad de tokens:** [`design-tokens.json`](../../../design-tokens.json).

Convenciones: `R#` = requisito, `X#` = no-requisito (out of scope), `T#` = criterio de aceptación verificable.

---

## §1 Tokens semánticos y paleta editorial cívica

- **R1 (Escala neutra cálida única):** toda la UI usa una única escala neutra cálida (`paper` `#f8f7f4` / `white` en claro; `slateBg` `#141413` / `slateSurface` `#191816` en oscuro) definida como tokens semánticos en `design-tokens.json`. No se usan colores hex sueltos en componentes ni gradientes decorativos.
- **R2 (Paleta semántica sobria):** el color cromático se reserva exclusivamente para:
  - acento institucional (`navy700` `#1e3a5f` en claro, `sky300` `#93c5fd` en oscuro) en foco, pestaña activa y enlaces;
  - estados verificables: `statusOk` (silencio positivo / pack íntegro), `statusWarn` (plazos estrictos / concepto jurídico abierto) y `statusDrift` (reforma detectada por SHA-256).
- **R3 (Contraste light/dark WCAG AA):** todo par texto/fondo principal cumple contraste ≥ 4.5:1 en ambos temas (`light` y `dark`). Los controles interactivos se identifican por su etiqueta de texto visible (contraste ≥ 4.5:1) y el anillo `:focus-visible` de R9, conforme a WCAG 1.4.11; los filetes neutros decorativos no requieren contraste 3:1.

## §2 Tipografía, forma y principio de revelación progresiva

- **R4 (3 familias tipográficas con rol estricto):**
  - `serif`: títulos principales, veredicto ciudadano y texto literal oficial de leyes/doctrina.
  - `sans`: controles, preguntas de entrada guiada, listas de acción y navegación.
  - `mono`: exclusivamente `citation_key`, hashes SHA-256 y diffs de reforma.
- **R5 (Geometría editorial de cuaderno abierto y formas naturales):** en lugar de cajas cerradas apiladas, la interfaz usa una superficie continua tipo cuaderno/documento separada por filetes finos (`1px solid`), líneas de acento lateral (`2px`–`3px`), radios suaves y orgánicos en campos de escritura (`10px`–`12px`) y cápsulas (`999px`) en atajos discretos. En escritorio (`≥ 960px`), la vista ciudadana aprovecha el ancho completo (`1240px`) y, al mostrar resultados, se despliega en dos columnas tipo cuaderno abierto (izquierda: relato, prueba y desambiguación; derecha: veredicto, secuencia y dossier).
- **R6 (Revelación progresiva ciudadana — cero muro de texto):**
  - La vista inicial por defecto (*Guía ciudadana* / *Citizen guide*) muestra únicamente: (1) entrada libre y ejemplos discretos, y (2) al enviar, la desambiguación y **una hoja de veredicto** con resumen llano, secuencia compacta, acciones concretas y plazo clave.
  - Los códigos de boletín (`BOE-A-*`), hashes SHA-256, textos literales y aristas del grafo quedan encapsulados en la vista secundaria (*Verificar base legal y grafo* / *Verify legal basis & graph*), accesible a 1 clic.

## §3 Cabecera estable, bilingüismo e interacción

- **R7 (Bilingüismo paralelo `EN | ES`):** toda la interfaz ofrece conmutación instantánea entre inglés y español mediante el control `EN | ES` en cabecera, manteniendo las fuentes oficiales literales en su idioma original.
- **R8 (Estabilidad geométrica de la cabecera):** cambiar de idioma (`EN` ↔ `ES`) o de estado de reforma no debe provocar saltos de línea ni desplazamientos de botones en la cabecera en viewports desktop (`≥ 820px`).
- **R9 (Accesibilidad de teclado):** todos los botones, tabs, checkboxes e inputs muestran anillo `:focus-visible` de alto contraste y las regiones dinámicas usan `aria-live="polite"`.
- **R10 (Tema inicial y sincronía con el SO):** el tema inicial del visor sigue la preferencia del sistema operativo (`prefers-color-scheme`) y se sincroniza en vivo con sus cambios mientras el usuario no haya intervenido. La conmutación manual mediante el botón de tema tiene prioridad: una vez usada, los cambios posteriores del SO no sobrescriben la elección del usuario.

---

## §4 Exclusiones (Out of Scope)

- **X1:** No se introduce un bundler ni framework JS/CSS externo mientras el visor estático de `docs/index.html` siga siendo un único archivo autocontenido para GitHub Pages.
- **X2:** No se traduce automáticamente el texto literal de artículos del BOE ni de ordenanzas municipales (deben mostrarse literales en su idioma oficial).
- **X3:** No se diseñan aún pantallas de administración de nodos Docker ni subida de PDFs para `antiquarIO` (corresponden a Q3).

---

## §5 Criterios de aceptación (Tests)

| Test | Requisitos | Verificación |
|---|---|---|
| **T1** (`citizen-first-no-wall-of-text`) | R6 | Al cargar `docs/index.html`, la vista activa es `Guía ciudadana` / `Citizen guide`; no se renderizan hashes SHA-256 ni artículos completos del BOE en el viewport inicial. |
| **T2** (`audit-tab-and-deep-link`) | R6 | Pulsar *"Ver artículos exactos del BOE →"* cambia a la pestaña de verificación y enfoca el artículo citado en el lector literal. |
| **T3** (`bilingual-stable-header`) | R7, R8 | Alternar `EN` ↔ `ES` traduce todos los textos de UI sin cambiar la altura de `.masthead` en desktop (`≥ 820px`). |
| **T4** (`light-dark-tokens-contrast`) | R1, R2, R3 | Alternar `light` ↔ `dark` aplica los tokens de `design-tokens.json` manteniendo legibilidad en veredicto, alertas de reforma y lector literal. |
| **T5** (`keyboard-focus-navigation`) | R9 | Tabular por tabs de caso, checkboxes, selector `EN | ES` y pestañas de vista muestra foco visible en todos los controles. |
| **T6** (`os-theme-sync`) | R10 | Al cargar `docs/index.html` con el SO en modo oscuro/claro, el visor arranca en ese tema; cambiar la preferencia del SO lo sincroniza en vivo hasta que se pulsa el botón de tema, tras lo cual la elección manual prevalece. |
