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
- **Intención visual:** Condensar en un solo lienzo monumental el corazón de *Ceniza y Corona*: un cuerpo prestado, una fe profanada, la soledad administrativa del poder y el vínculo roto entre dos monstruos bajo una lluvia silenciosa de ceniza. Sin grandilocuencia heroica ni clichés de anime.

---

## Prompt principal — Key Art Panorámico (Composición con figuras y trono)

> Recomendado como imagen principal del menú. Equilibra el espacio negativo de la interfaz Ren'Py con un punto focal dramático en el tercio centro-derecho.

```text
Widescreen 16:9 dark fantasy visual novel title screen key art, monumental late-medieval oil painting blended with high-craft cinematic matte painting, painted in the grim painterly tradition of Old Masters chiaroscuro and Zdzisław Beksiński atmospheric dread without surreal abstraction.

COMPOSITION & UI SAFE ZONES:
Asymmetrical rule-of-thirds layout engineered for title screen UI legibility. The lower-left quadrant consists of deep, uncluttered obsidian shadow, dark weathered flagstones, and low drifting ash mist providing clean dark negative space for vertical menu navigation. The upper-right quadrant opens into a vast, somber, low-contrast vaulted sky of bruised charcoal storm clouds and drifting pale ash, leaving uncluttered dark negative space for a top-right title. The main focal axis sits across the center and center-right foreground-to-midground.

SUBJECTS & SYMBOLIC NARRATIVE:
On a stepped dais inside a ruined, roofless obsidian-and-stone cathedral hall perched at the rim of a colossal volcanic crater, an oversized archaic throne of worn gold-leaf and dark charred oak stands slightly off-center right. Seated heavily upon the throne in three-quarter profile, partially veiled in deep shadow, is a towering three-meter demon overlord with ash-and-dying-ember skin, elongated six-fingered hands, and long curved horns rising like dark cathedral spires. Crucially, over his black ceremonial mantle he wears a battered, incongruous brown wool village priest's rope belt and a small scorched wooden rosary coiled around his wrist and hanging over the armrest; a thin, crooked, tarnished iron crown rests asymmetrically between his horns. Resting on the stone armrest beside a cold brass bell and a scattered ledger parchment is a faint spectral hint of a human hand's shadow. Standing slightly behind and to the right of the throne, partially turned away toward the ash-choked horizon, is a tall, lean woman with long silver-white hair caught in dry wind, pale grey-blue tired eyes, hollow cheeks, dark slate-blue weathered adventurer's longcoat over blackened mail, small emerging black horns, holding a chipped-guard longsword pointed downward into the cracked stone floor. Far below in the misty background abyss beyond shattered Gothic stained-glass lancets pierced with arrow holes, the distant curved wall of a massive dark crater and tiny pale embers of a burning medieval valley fade into cold fog.

LIGHTING, COLOR & ATMOSPHERE:
Severe Rembrandtesque chiaroscuro with a low-key exposure ratio. Primary key light: a cold, pale overcast silver-white dawn beam cutting diagonally from the upper-left through broken stone tracery, catching floating volumetric ash particles, weathered wool texture, hammered iron, and silver hair. Secondary practical warm accent: a single low, dying oil-lamp amber glow (#c9a26d) from the floor steps warming the scorched wooden rosary, cracked oak throne, and faint dry ember undertones on skin. A whisper-subtle, eerie pale blue-green mana luminescence clings to the deep crater mist far below. Strict muted desaturated palette: obsidian charcoal (#0a0a0c), cold slate grey, parchment bone white, worn wool umber, tarnished antique gold (#c9a26d), and dried rust-crimson accents.

TECHNICAL & TEXTURAL EXECUTION:
Visible impasto oil brushwork in highlights, glazed dark transparent shadows, fine canvas grain, subtle lens vignette around the perimeter, atmospheric aerial perspective with drifting fine grey ash flakes caught in shallow depth-of-field motion, 35mm anamorphic cinema framing equivalent, museum-grade dark fantasy illustration, razor-sharp material fidelity on hammered iron, scorched wood, damp basalt, frayed rope, and weathered leather.

NEGATIVE / STRICT CONSTRAINTS:
Strictly no text, no title typography, no letters, no watermark, no logo, no signature, no UI buttons, no borders or frames. No anime cel-shading, no glossy 3D CGI sheen, no heroic bright golden rays, no fiery Hollywood explosions, no glowing neon magic, no sexualized armor, no explicit gore, no clichés. Tone must feel solemn, tragic, cold, bureaucratic, hollow, and haunted.
```

---

## Prompt alternativo — Naturaleza muerta simbólica (Enfoque minimalista y sin spoilers)

> Alternativa sobria y atemporal al estilo de los bodegones barrocos holandeses (*vanitas*): ideal si prefieres que el menú principal no revele la forma demoníaca avanzada antes del Arco 4 y anticipe el tono literario de `00_estilo.md`.

```text
Widescreen 16:9 dark fantasy visual novel main menu key art, solemn baroque vanitas still-life oil painting blended with cinematic dark matte painting.

COMPOSITION & UI SAFE ZONES:
Wide horizontal 16:9 composition with generous, calm dark negative space across the entire left third (deep velvet-black stone shadow and soft vignette for vertical menu buttons) and the upper-right sky/wall expanse (muted charcoal plaster and rising wisps of cold smoke for a top-right title). The sculptural still-life centerpiece sits anchored in the lower center-right third upon a long, scarred dark-oak table carved from old church wood and obsidian slabs.

SUBJECTS & SYMBOLIC ELEMENTS:
Resting directly in a shallow drift of fine grey volcanic ash on the dark oak table: a battered, tarnished thin iron crown set crooked beside a scorched wooden village priest's rosary with frayed hemp cord and a dented bronze wedding ring. Partially tucked beneath the iron crown lies an open, yellowed, cheap paper notebook covered in dense, illegible tiny dark-ink tallies and notes, weighted down by a corroded antique brass pocket watch stopped dead and a dark crow-feather quill stained with wet black ink. Beside them stands a single half-melted tallow candle burning with a thin, unsteady warm-amber flame (#c9a26d), casting long raking shadows across the ash. Behind the table, softly out of focus through a tall cracked Gothic arch window pierced with splintered wood, stretches a bleak late-medieval valley swallowed by ash-grey mist under two faint pale moons barely piercing bruised storm clouds, with a dark weathered bronze church bell hanging motionless in the upper-left-center silhouette.

LIGHTING, COLOR & ATMOSPHERE:
Extreme low-key Caravaggio and Georges de La Tour chiaroscuro. Warm single-candle practical key light (2200K antique amber #c9a26d) illuminating the metallic edges of the crooked iron crown, wood grain of the rosary beads, dried wax drips, and ash dust; counterbalanced by a cold, steel-blue twilight rim light (6500K) filtering through the broken cathedral window onto the drifting airborne ash motes. Muted desaturated color harmony: deep pitch obsidian (#0a0a0c), ash pewter, oxidized iron, bone ivory parchment, burnt umber, tarnished gold-amber (#c9a26d), and a barely perceptible cold teal-grey mana haze in the distant valley.

TECHNICAL & TEXTURAL EXECUTION:
Painterly visible oil brushstrokes on heavy linen canvas, rich micro-textures of porous ash, oxidized hammered iron, charred cedar beads, melted wax, damp stone, and worn parchment. Shallow cinematic depth of field equivalent to a 50mm f/2.0 vintage cinema lens on 35mm film, subtle dark corner falloff, museum-grade dark fantasy key art.

NEGATIVE / STRICT CONSTRAINTS:
Strictly no readable text, no legible handwriting, no letters, no numbers, no logos, no watermarks, no signatures, no UI elements. No glowing fantasy runes, no neon magic, no bright heroic sunlight, no cartoon gothic tropes, no blood gore, no human figures. Mood: suffocating stillness, corrupted faith, cold bureaucracy, ash, and hollow sovereignty.
```

---

## Notas de generación y postproducción

1. **Modelo sugerido:** Gemini (Imagen 3 / Imagen 4 / Nano Banana Pro) con relación de aspecto explícita `16:9`.
2. **Coherencia con el menú de Ren'Py (`game/gui.rpy`):**
   - Si el blanco del título (`#ffffff`) compite con la parte superior derecha del render final, aplicar un degradado radial suave de negro (`#0a0a0c` al 45 % de opacidad) en los bordes izquierdo y superior derecho antes de exportar a `1280x720`.
   - Emparejar siempre con la pista `bgm_00_menu_ceniza_y_corona` (`64 BPM`, Re menor, chelo solo + piano apagado + campana lejana).
