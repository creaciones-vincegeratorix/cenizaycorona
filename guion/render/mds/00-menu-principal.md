# Menú Principal — «Ceniza y Corona»

- **ID:** `00-menu-principal`
- **Tipo:** Fondo de pantalla de título / Key Art del Menú Principal (`gui.main_menu_background`)
- **Arco:** Sistema / Obra completa (síntesis visual sin spoilers explícitos de finales)
- **Guion de referencia:** `guion/00_biblia.md`, `guion/00_estilo.md`, `guion/00_musica_bgm.md` (`bgm_00_menu_ceniza_y_corona`)
- **Integración Ren'Py:** `game/images/gui/main_menu_bg.png` (o ruta configurada en `game/gui.rpy` → `define gui.main_menu_background`)
- **Resolución recomendada:** `1920x1080` (aspecto `16:9`, reescalable limpiamente a `1280x720` nativo de `gui.init(1280, 720)`)
- **Zonas seguras de UI (`game/gui.rpy`):**
  - **Esquina superior derecha (`xalign 0.97, yalign 0.06`):** Título principal en blanco (`#ffffff`) con contorno oscuro. Debe mantenerse despejada con cielo/bóveda de ceniza oscura y bajo contraste.
  - **Columna inferior izquierda (`xalign 0.04, yalign 0.90`):** Botonera vertical de navegación (*Comenzar, Cargar, Historial, Preferencias, Acerca de, Ayuda, Salir*). Debe quedar sumida en sombra profunda de obsidiana y niebla baja para máxima legibilidad.
  - **Esquina inferior derecha (`xalign 0.97, yalign 0.97`):** Número de versión en gris tenue (`#b0b0ba`).
  - **Acento de interfaz:** `#c9a26d` (oro viejo / ámbar de vela / bronce gastado).
- **Intención visual:** Condensar en un solo lienzo monumental el corazón de *Ceniza y Corona*: un cuerpo prestado, una fe profanada, la soledad administrativa del poder y el vínculo roto entre dos monstruos bajo una lluvia silenciosa de ceniza. Estilo animesco dibujado oscuro fusionado con fantasía oscura lovecraftiana, sin grandilocuencia heroica ni clichés brillantes de shonen.

---

## Prompt principal — Key Art Panorámico (Composición con figuras y trono)

> Recomendado como imagen principal del menú. Equilibra el espacio negativo de la interfaz Ren'Py con un punto focal dramático en el tercio centro-derecho.

```text
Widescreen 16:9 dark fantasy visual novel title screen key art, monumental hand-drawn dark anime illustration blended with Lovecraftian dark fantasy art, detailed ink linework and painterly gothic shading, atmospheric eldritch dread and solemn chiaroscuro.

COMPOSITION & UI SAFE ZONES:
Asymmetrical rule-of-thirds layout engineered for title screen UI legibility. The lower-left quadrant consists of deep, uncluttered obsidian shadow, dark weathered basalt flagstones, and low drifting ash mist providing clean dark negative space for vertical menu navigation. The upper-right quadrant opens into a vast, somber, low-contrast vaulted sky of bruised charcoal storm clouds and drifting pale ash, leaving uncluttered dark negative space for a top-right title. The main focal axis sits across the center and center-right foreground-to-midground.

SUBJECTS & SYMBOLIC NARRATIVE:
On a stepped dais inside the ruined, roofless dark basalt audience hall at the summit of the towering central black stone castle of Rikarisu, an oversized archaic throne of worn dark oak and tarnished gold-leaf stands slightly off-center right. Seated heavily upon the throne in three-quarter profile, partially veiled in deep shadow, is Kazuki inside Vorgath's body: a towering three-meter-tall broad-shouldered male demon sovereign with smooth dark ember-charcoal skin (no scales), elongated six-fingered hands, sharp aristocratic face with glowing banked-coal amber eyes, and exactly two long symmetrical curved black horns sweeping upward like dark cathedral spires. Crucially, over his heavy floor-length black ceremonial mantle trimmed with tarnished silver he wears Eberardo's battered, incongruous brown wool village priest's hemp rope belt and a small scorched wooden rosary coiled around his wrist and hanging over the armrest; a thin, crooked, tarnished iron crown rests asymmetrically between his two horns. Standing slightly behind and to the right of the throne, partially turned away toward the ash-choked horizon, is Serafina 'Sera' Vhal as a demoness: a tall, lean 28-year-old woman with long silver-white hair caught in dry wind, pale grey-blue tired eyes with dark circles, hollow cheeks, smooth faintly luminous pale ash-grey skin (no scales), exactly two small symmetrical curved black horns rising from her forehead, wearing sleek blackened ceremonial plate armour with dark slate-blue mantle accents and a small thin tarnished iron crown, holding her chipped-guard longsword pointed downward into the cracked stone floor. Far below beyond the castle's broken dark stone battlements stretches the walled demon city of Rikarisu inside its colossal volcanic crater — massive rough-hewn rock rampart walls and dense terraced rock-and-stone houses fading into cold ash fog.

LIGHTING, COLOR & ATMOSPHERE:
Severe dramatic chiaroscuro with a low-key exposure ratio. Primary key light: a cold, pale overcast silver-white dawn beam cutting diagonally from the upper-left through broken black stone pillars, catching floating ash particles, weathered wool texture, hammered iron, and silver hair. Secondary practical warm accent: a single low, dying oil-lamp amber glow (#c9a26d) from the floor steps warming the scorched wooden rosary, cracked oak throne, and faint dull ember undertones on skin. A whisper-subtle, eerie pale teal-green mana luminescence clings to the deep crater mist far below. Strict muted desaturated palette: obsidian charcoal (#0a0a0c), basalt rock grey, parchment bone white, worn wool umber, tarnished antique gold (#c9a26d), and dried rust-crimson accents.

TECHNICAL & TEXTURAL EXECUTION:
Crisp hand-drawn dark anime ink linework paired with painterly gothic shading, fine textured brushwork, subtle vignette around the perimeter, atmospheric aerial perspective with drifting fine grey ash flakes, museum-grade dark fantasy visual novel CG key art, sharp material fidelity on hammered iron, scorched wood, damp basalt rock, frayed rope, and weathered leather.

NEGATIVE / STRICT CONSTRAINTS:
Strictly no text, no title typography, no letters, no watermark, no logo, no signature, no UI buttons, no borders or frames. No bright glossy shonen anime tropes, no glossy 3D CGI sheen, no heroic bright golden rays, no fiery Hollywood explosions, no glowing neon magic, no sexualized armor, no explicit gore, no extra horns, no scales. Tone must feel solemn, tragic, cold, bureaucratic, hollow, and haunted.
```

---

## Prompt alternativo — Naturaleza muerta simbólica (Enfoque minimalista y sin spoilers)

> Alternativa sobria y atemporal al estilo de los bodegones barrocos holandeses (*vanitas*): ideal si prefieres que el menú principal no revele la forma demoníaca avanzada antes del Arco 4 y anticipe el tono literario de `00_estilo.md`.

```text
Widescreen 16:9 dark fantasy visual novel main menu key art, hand-drawn dark anime illustration blended with Lovecraftian dark fantasy gothic vanitas still-life, detailed ink linework and painterly gothic shading.

COMPOSITION & UI SAFE ZONES:
Wide horizontal 16:9 composition with generous, calm dark negative space across the entire left third (deep velvet-black stone shadow and soft vignette for vertical menu buttons) and the upper-right sky/wall expanse (muted charcoal plaster and rising wisps of cold smoke for a top-right title). The sculptural still-life centerpiece sits anchored in the lower center-right third upon a long, scarred dark-oak table carved from old church wood and dark basalt slabs.

SUBJECTS & SYMBOLIC ELEMENTS:
Resting directly in a shallow drift of fine grey volcanic ash on the dark oak table: a battered, tarnished thin iron crown set crooked beside a scorched wooden village priest's rosary with frayed hemp cord and a dented bronze wedding ring. Partially tucked beneath the iron crown lies an open, yellowed, cheap paper notebook covered in dense, illegible tiny dark-ink tallies and notes, weighted down by a corroded antique brass pocket watch stopped dead and a dark crow-feather quill stained with wet black ink. Beside them stands a single half-melted tallow candle burning with a thin, unsteady warm-amber flame (#c9a26d), casting long raking shadows across the ash. Behind the table, softly out of focus through a tall cracked Gothic arch window pierced with splintered wood, stretches a bleak late-medieval valley swallowed by ash-grey mist under two faint pale moons barely piercing bruised storm clouds, with a dark weathered bronze church bell hanging motionless in the upper-left-center silhouette.

LIGHTING, COLOR & ATMOSPHERE:
Extreme low-key dramatic chiaroscuro. Warm single-candle practical key light (2200K antique amber #c9a26d) illuminating the metallic edges of the crooked iron crown, wood grain of the rosary beads, dried wax drips, and ash dust; counterbalanced by a cold, steel-blue twilight rim light (6500K) filtering through the broken window onto the drifting airborne ash motes. Muted desaturated color harmony: deep pitch obsidian (#0a0a0c), ash pewter, oxidized iron, bone ivory parchment, burnt umber, tarnished gold-amber (#c9a26d), and a barely perceptible cold teal-grey Lovecraftian mana haze in the distant valley.

TECHNICAL & TEXTURAL EXECUTION:
Crisp hand-drawn dark anime ink linework blended with rich painterly gothic shading and micro-textures of porous ash, oxidized hammered iron, charred cedar beads, melted wax, damp stone, and worn parchment. Shallow cinematic depth of field, subtle dark corner falloff, high-craft dark fantasy visual novel key art.

NEGATIVE / STRICT CONSTRAINTS:
Strictly no readable text, no legible handwriting, no letters, no numbers, no logos, no watermarks, no signatures, no UI elements. No glowing fantasy runes, no neon magic, no bright heroic sunlight, no bright cartoon tropes, no blood gore, no human figures. Mood: suffocating stillness, corrupted faith, cold bureaucracy, ash, and hollow sovereignty.
```

---

## Notas de generación y postproducción

1. **Modelos locales sugeridos:** Qwen-Image-2.1-Turbo (`Q8_0`) o MiniMax-H3-Image (`Q8_0`) vía `sd-cli` / `batch_render.py` con relación de aspecto explícita `16:9` (`1920x1088` alineado a múltiplo de 32, recortado o reescalado a `1920x1080`).
2. **Coherencia con el menú de Ren'Py (`game/gui.rpy`):**
   - Si el blanco del título (`#ffffff`) compite con la parte superior derecha del render final, aplicar un degradado radial suave de negro (`#0a0a0c` al 45 % de opacidad) en los bordes izquierdo y superior derecho antes de exportar a `1280x720`.
   - Emparejar siempre con la pista `bgm_00_menu_ceniza_y_corona` (`64 BPM`, Re menor, chelo solo + piano apagado + campana lejana).
