# Biblia Cinematográfica y Prompts de Video para Gemini (Veo) — «Ceniza y Corona»

Catálogo completo de prompts detallados en **inglés técnico cinematográfico** diseñados para generar videos de alta calidad en **Gemini (Veo 2 / Veo 3)** para la novela visual oscura *Ceniza y Corona*. Incluye:

1. **Video Introductorio (Opening Cinemático, 16:9)** — del corredor de la muerte en Tokio al despertar en un cuerpo robado.
2. **Video Promocional Oficial (Tráiler Horizontal, 16:9)** — para YouTube, Steam, itch.io y web.
3. **Video Promocional para TikTok / Reels / Shorts (Formato Vertical, 9:16)** — montaje de alto impacto visual con zonas seguras para interfaz móvil.
4. **Videos de los Tres Finales Canónicos (Arcos 6 — excluye finales malos):**
   - **Arco 6 — Overlord** (`6-overlord.md`): victoria hueca y burocracia eterna.
   - **Arco 6b — Héroe Victoria** (`6b-heroe-victoria.md`): la luz que cuesta.
   - **Arco 6c — Héroe Muerte y Paz** (`6c-heroe-muerte-paz.md`): la que firma sobre la ceniza.

Cada pieza contiene:
- **Ficha técnica y dramática** alineada con `guion/00_biblia.md`, `guion/00_estilo.md` y `guion/00_musica_bgm.md`.
- **Prompt Maestro listo para copiar y pegar en Gemini / Veo** (plano secuencia o montaje continuo autosuficiente con dirección de cámara, óptica, iluminación, física atmosférica, colorimetría y diseño sonoro nativo).
- **Desglose modular por planos (Shots A–D)** en inglés técnico, pensado para generar secuencias de 6–8 segundos en Veo y ensamblar piezas largas (30–60 s) con coherencia visual absoluta en edición.

---

## 1. Guía de dirección y uso con Gemini (Veo)

1. **Por qué en inglés técnico cinematográfico:** Los modelos de generación de video de Gemini (Veo) interpretan con mucha mayor precisión la física de cámara, ópticas anamórficas, ratios de contraste, temperatura de color en Kelvin, velocidad de obturación, movimiento de partículas y mezcla diegética cuando el prompt emplea léxico estándar de dirección de fotografía y postproducción en inglés.
2. **Dos modos de producción:**
   - **Modo directo (1 clip insignia):** Copia y pega el **Prompt Maestro** tal cual en Gemini para obtener una pieza condensada de máxima calidad visual y sonora.
   - **Modo montaje completo (tráiler / cinemática de 30–60 s):** Genera cada uno de los **Shots modulares** por separado (6–8 s por clip), manteniendo las semillas/referencias visuales de los personajes (`guion/render/mds/00-personajes-fg/`), y sincronízalos sobre las pistas correspondientes de `guion/00_musica_bgm.md`.
3. **Identidad visual global (Consistencia obligatoria):**
   - **Arco 0 (Tokio moderno):** Fotografía cinematográfica realista en 35 mm anamórfico, grano fino de película, iluminación fluorescente verdosa (`4300K` con tinte verde institucional) y vapor de sodio nocturno, encuadres geométricos rígidos y claustrofóbicos.
   - **Mundo fantástico (Continente Central, Milis, Continente Demoníaco):** Pintura al óleo de fantasía oscura en movimiento fundida con cinematografía *live-action* táctil de estética medieval tardía (*chiaroscuro* barroco, paleta desaturada de negro obsidiana `#0a0a0c`, gris ceniza, lana marrón, hueso y acentos selectivos de ámbar `#c9a26d`, sangre seca y maná azul-verdoso pálido).
4. **Reglas de contenido (NO negociables — `guion/00_biblia.md` y `guion/00_estilo.md`):**
   - **Cero** violencia sexual explícita, desnudez o violencia gráfica contra menores. Todo el horror se comunica mediante simbolismo, luz fría, objetos, silencio, ceniza y secuelas.
   - **Cero** gore gratuito, estética anime brillante, explosiones de tráiler superheroico, neones modernos o tipografías superpuestas generadas por el modelo (los textos, logotipos y créditos se añaden siempre en postproducción limpia).
5. **Integración técnica en Ren'Py (para Intro y Finales 6 / 6b / 6c):**
   - Exportar en **WebM (VP9 + Opus)** o **MP4 (H.264 + AAC)** a `1280x720` o `1920x1080`, `24 fps`, audio normalizado a `-14 LUFS`.
   - Reproducción en Ren'Py:
     ```renpy
     $ renpy.movie_cutscene("videos/intro_ceniza_y_corona.webm")
     ```

---

## 2. Índice maestro de videos

| ID | Pieza | Formato | Resolución / FPS | Duración objetivo | BGM de referencia (`00_musica_bgm.md`) |
|---|---|---|---|---|---|
| `vid_00_intro` | Video Introductorio (Opening) | `16:9` horizontal | `1920x1080` · `24 fps` | 8–10 s (maestro) / 30–40 s (4 shots) | `bgm_a0_celda_y_tramites` → `bgm_a0_el_umbral` → `bgm_00_menu_ceniza_y_corona` |
| `vid_00_promo_16x9` | Video Promocional Oficial | `16:9` horizontal | `1920x1080` · `24 fps` | 8–10 s (maestro) / 45–60 s (4 shots) | `bgm_00_menu_ceniza_y_corona` + `bgm_a4_la_punalada_transposicion` |
| `vid_00_promo_tiktok_9x16` | Video Promocional TikTok / Reels | `9:16` vertical | `1080x1920` · `24 fps` | 8–10 s (maestro) / 24–32 s (4 shots) | `bgm_00_menu_ceniza_y_corona` (corte seco) → `bgm_a3_salvamento_sera` / `bgm_a5_batalla_brumalbajo` |
| `vid_a6_overlord` | Final Canónico: Arco 6 — Overlord | `16:9` horizontal | `1920x1080` · `24 fps` | 8–10 s (maestro) / 30–40 s (3 shots) | `bgm_a6_palacio_asura_corona` → `bgm_a6_eternidad_y_notas` |
| `vid_a6b_heroe_victoria` | Final Canónico: Arco 6b — Héroe Victoria | `16:9` horizontal | `1920x1080` · `24 fps` | 8–10 s (maestro) / 30–40 s (3 shots) | `bgm_a6b_luz_que_cuesta` |
| `vid_a6c_heroe_muerte_paz` | Final Canónico: Arco 6c — Héroe Muerte y Paz | `16:9` horizontal | `1920x1080` · `24 fps` | 8–10 s (maestro) / 30–40 s (3 shots) | `bgm_a6c_tienda_punalada` → `bgm_a6c_tratado_en_liria` → `bgm_a6c_epilogo_la_que_firma` |

---

## 3. Video Introductorio (`vid_00_intro`) — Opening Cinemático

- **Ubicación narrativa:** Previo al menú o al pulsar *Comenzar* (puente entre `0-introduccion.md` y `1-un-nuevo-mundo.md`).
- **Tono y ritmo:** Clínico, hipnótico, desasosegante. El paso del mundo moderno (frío, fluorescente, burocrático) al mundo medieval fantástico (húmedo, sacro-corrompido, cubierto de ceniza) debe ocurrir como un *match-cut* o una transición física continua sin cortes bruscos de fantasía comercial.
- **BGM y sonido:** Empieza con zumbido fluorescente de 60 Hz y tictac seco (`bgm_a0_celda_y_tramites`), cruza el latido y campana sumergida (`bgm_a0_el_umbral`) y resuelve en el chelo grave de `bgm_00_menu_ceniza_y_corona`.

### Prompt Maestro (Gemini / Veo — Plano continuo de transición)

```text
Cinematic widescreen 16:9 opening sequence for a grim dark-fantasy visual novel, shot at 24fps with 35mm anamorphic film aesthetics seamlessly morphing into painterly dark-fantasy oil-painting cinematography.

VISUAL SEQUENCE & CAMERA CHOREOGRAPHY:
Opens on an extreme close-up, locked tripod transitioning into an inexorable slow dolly-in (40mm anamorphic lens, T2.0, shallow depth of field), inside a sterile Japanese detention cell bathed in sickly flickering 4300K greenish fluorescent overhead light. On a bolted grey metal shelf sits a cheap paper notepad covered in cramped illegible ink lines and a plastic ballpoint pen; a pale, thin Japanese man's hand rests motionless beside it. As the fluorescent tube flickers violently once and cuts to near-black, the camera tilts rapidly downward in a seamless vertical match-move—plunging through a dark wooden trapdoor abyss where white clinical light shrinks overhead and cold surgical blue-white magic mist rushes upward past the lens. The downward motion smoothly decelerates and resolves inside a dimly lit late-medieval stone vault: wet flagstones, hanging brass lamps glowing with eerie pale blue-green mana light, and a weathered bronze church bell swinging slowly in the vaulted shadow. Through a narrow Gothic lancet arch beyond, fine grey volcanic ash drifts silently across a desolate twilight valley beneath two faint pale moons. In the foreground, a weathered forty-year-old village priest's scarred hand—wearing a dull bronze wedding ring and clutching a scorched wooden rosary—twitches awake on coarse brown wool, fingers slowly closing around a tarnished thin iron crown half-buried in ash.

LIGHTING, COLOR & TEXTURE:
Deliberate visual metamorphosis from gritty photorealistic Japanese neo-noir (desaturated institutional beige, sterile fluorescent green-white, heavy 35mm film grain) into tactile dark-fantasy chiaroscuro oil-painting realism (deep obsidian shadow, ash grey, worn chocolate wool, antique candle amber #c9a26d, cold surgical blue-white mana highlights). Volumetric dust and drifting ash motes suspended in diagonal shafts of light.

AUDIO & SOUND DESIGN:
Starts with a sterile 60Hz fluorescent hum and a cold mechanical wall-clock tick; snaps into a hollow muffled wooden trapdoor thud followed by subterranean rushing wind and a fading hospital monitor pulse; dissolves into one deep, slightly detuned medieval bronze church bell tolling in vast stone reverb, accompanied by a lone, mournful solo cello sustaining a stark low D-minor drone. Strictly no voiceover, no lyrics, no bright heroic music.

STRICT CONSTRAINTS:
Zero readable text, zero on-screen titles, zero logos, zero watermarks, zero anime cel-shading, zero graphic gore, zero hanging body shown—only abstract vertical descent and atmospheric dread. Maintain physical weight, slow deliberate pacing, and oppressive solemnity throughout.
```

### Desglose modular por planos (Opcional para Intro de 32–40 s)

- **Shot A — Celda n.º 4 (`0:00–0:08`):**
  ```text
  Widescreen 16:9 gritty photorealistic 35mm anamorphic film shot, 24fps, 50mm lens T2.0. Slow creeping dolly-in inside a quiet Japanese detention cell at 6:12 AM under harsh buzzing 4300K greenish fluorescent light. Kazuki Tōdō, a pale hollow-cheeked 27-year-old Japanese office worker in a cheap grey uniform, sits motionless on a thin floor mattress, eyes completely empty, holding a cheap ballpoint pen poised above a cramped hospital notepad without writing. Micro-flicker in the fluorescent tube, dust motes hanging in dead air. Audio: sterile 60Hz electrical hum, distant muffled institutional clock tick, faint muted felt-piano minor-second note. No text, no watermark, no dramatic camera shake.
  ```
- **Shot B — El Umbral / La Caída (`0:08–0:16`):**
  ```text
  Widescreen 16:9 abstract dark psychological thriller POV shot, 24fps, ultra-wide 18mm anamorphic lens, natural motion blur. Looking straight down into pitch blackness as a pale wooden trapdoor opens; the camera drops smoothly into vertical vertigo while a sterile white circular shaft of ceiling light shrinks far above. Halfway through the descent, cold blue-white spectral mana mist and wet ancient stone arches materialize from below, replacing modern concrete with cavernous medieval vaulting. Audio: dry mechanical latch click, deep sub-bass air rush, fading clinical pulse morphing into a cavernous muffled bronze church bell. Strictly no body visible, no gore, no text, no watermark.
  ```
- **Shot C — El Cuerpo Prestado (`0:16–0:24`):**
  ```text
  Widescreen 16:9 dark fantasy oil-painting-in-motion cinematic shot, 24fps, 35mm vintage cinema lens, heavy Caravaggio chiaroscuro. Slow tracking close-up across a dim adobe village room at dawn; cold white sunlight filters through rough linen curtains onto a tarnished bronze mirror. In the distorted bronze reflection stands Eberardo de Liria, a weathered 40-year-old Mediterranean village priest in a coarse brown wool robe with grey-streaked hair and stubble; his hands automatically fold in prayer, then pause unnaturally as his tired brown eyes go completely cold and calculating, an uncanny hollow calm settling over his face. Audio: hushed wooden chapel harmonium drone, faint cracked parish bell in the distance, dry lute pluck. No text, no watermark, no anime style.
  ```
- **Shot D — Ceniza y Corona (`0:24–0:32`):**
  ```text
  Widescreen 16:9 epic grim dark-fantasy matte painting in motion, 24fps, slow majestic crane pull-back (28mm anamorphic lens). Begins tight on a battered brown priest's rope belt and scorched wooden rosary lying in grey volcanic ash beside a thin crooked iron crown on dark obsidian stone; the crane rises and pulls back through shattered arrow-pierced cathedral stained glass to reveal a colossal volcanic crater rim under two pale moons as fine ash falls like snow across five dark continents of mist and distant ember fires. Audio: haunting solo cello descending D-minor motif swelling over deep pipe organ pedal and distant wind. No text, no title card, no watermark.
  ```

---

## 4. Video Promocional Oficial (`vid_00_promo_16x9`) — Tráiler Horizontal 16:9

- **Uso:** YouTube, página de Steam / itch.io, presentación del juego en redes horizontales.
- **Concepto dramático:** Vender la premisa radical de *Ceniza y Corona* sin recurrir a clichés de isekai luminoso: *«No reencarnó un héroe. Reencarnó un trámite con hambre.»* Contraste brutal entre fe humilde, supervivencia sucia, ascenso demoníaco en el cráter de Rikarisu, guerra de desgaste y tres destinos irreparables.
- **BGM y sonido:** Comienza contenido y ominoso (`bgm_00_menu_ceniza_y_corona`), acelera con tensión orgánica y percusión grave (`bgm_a4_la_punalada_transposicion` / `bgm_a5_batalla_brumalbajo`) y corta a un silencio frío con una última nota de piano apagado.

### Prompt Maestro (Gemini / Veo — Pieza Teaser Flagship 16:9)

```text
High-prestige widescreen 16:9 dark fantasy video game teaser trailer sequence, 24fps, painterly late-medieval oil painting fused with tactile 35mm anamorphic cinema realism, severe chiaroscuro lighting, muted desaturated palette with antique gold (#c9a26d), ember orange, and pale teal-blue mana accents.

VISUAL CHOREOGRAPHY & CONTINUOUS CINEMATIC FLOW:
A sweeping, hypnotic dark camera push-in through a wind-scoured obsidian corridor of shattered Gothic arches where fine grey volcanic ash streams horizontally through diagonal beams of cold pale light. In the foreground, a weathered brown wool priest's sleeve and scarred human hand cross through frame, shadow stretching across stone until the shadow itself morphs into a towering three-meter horned silhouette with six-fingered hands. Passing through a veil of thick black smoke and ash, the camera glides smoothly into a colossal open-sky obsidian throne room carved inside a volcanic crater under a ghostly pale green-tinted moon: on a battered gold-and-oak throne sits the ember-skinned demon overlord with cathedral-spire horns, wearing a frayed priest's rope belt and burnt wooden rosary under a crooked iron crown. Flanking the steps in sharp atmospheric depth, a lean silver-haired swordswoman in dark slate-blue weathered coat and blackened mail—pale grey-blue exhausted eyes, emerging small black horns—raises a chipped longsword wreathed in razor-sharp pale blue-white wind magic as sparks and ash swirl violently upward. In the distant misty background visible through broken arches, long marching silhouettes of medieval armies with pikes and torches clash across a muddy fog-choked valley while a lone young armored figure in a blue tunic clutches a faint golden glowing pocket watch against the approaching darkness.

CAMERA, LIGHTING & MOTION PHYSICS:
Fluid Steadicam-to-crane forward push (32mm anamorphic lens, T2.0, 180-degree shutter for authentic filmic motion cadence). Subtle anamorphic oval bokeh on drifting ember sparks and distant torches. Raking cold moonlight (6500K) carving sculptural rims along hammered iron, damp basalt, tattered wool, and silver hair, contrasted against dying hearth embers (2200K). Slow-motion micro-physics on drifting ash flakes, wind-whipped cloak fabric, and swirling pale mana mist.

AUDIO & SOUND DESIGN:
Haunting solo cello playing a stark descending dark D-minor motif over a deep subterranean pipe organ pedal tone; layered with howling volcanic crater wind, the distant toll of a cracked bronze church bell, low tribal frame-drum heartbeat rising steadily in intensity, a single crisp metallic scrape of steel unsheathing, ending in an abrupt dead-silent drop with one cold muted upright felt-piano note lingering in cavernous stone reverb. Strictly instrumental, no voiceover, no lyrics.

STRICT CONSTRAINTS:
No text, no title cards, no UI overlays, no watermarks, no logos. No bright anime tropes, no cheerful fantasy sparkle, no modern electronic effects, no explicit gore or sexualized visuals. Tone: cold, literary, oppressive, darkly majestic, tragic, and unforgettable.
```

### Desglose modular por planos (Opcional para Tráiler completo de 45–60 s)

- **Shot 1 — El Gancho: Dos Mundos (`0:00–0:10`):**
  ```text
  Widescreen 16:9 dark psychological cinema, 24fps, 35mm anamorphic lens. Slow push-in on a cold fluorescent Japanese detention room table with an open cramped notepad and cheap ballpoint pen; as overhead light flickers black, warm oil-lamp light replaces it seamlessly on the exact same tabletop position, transforming the notepad into a medieval leather parish ledger stained with dry ash beside a scorched wooden rosary. Heavy chiaroscuro, tactile wood and paper grain. Audio: crisp pen scratch transforming into a tolling cracked village church bell and low cello drone. No text, no watermark.
  ```
- **Shot 2 — La Huida y la Espada de Viento (`0:10–0:22`):**
  ```text
  Widescreen 16:9 dark fantasy oil-painting cinematography, 24fps, dynamic low-angle handheld tracking shot (35mm lens, subtle gritty shake). Nighttime ambush on a narrow stone canal bridge overlooking a windswept ash-cliff port city under black clouds. Serafina Vhal, a tall lean 28-year-old woman with messy silver-white hair, deep dark eye circles, and a tattered slate-blue longcoat over chainmail, drops from the stone parapet in a lethal, surgical arc—her chipped-guard longsword slicing diagonally through swirling pale blue-white wind magic that scatters dark ash and hooded bounty hunters into mist. Cold moonlight, wet cobblestones, zero heroic anime flashiness—raw, fast, precise, merciless. Audio: sharp slashing violin staccato, crisp wind-burst whoosh, cold steel ring, pounding frame drums. No text, no gore, no watermark.
  ```
- **Shot 3 — El Trono del Cráter y la Guerra (`0:22–0:36`):**
  ```text
  Widescreen 16:9 monumental dark fantasy matte painting in motion, 24fps, soaring low-angle aerial crane pull-back (24mm anamorphic lens). Inside the cyclopean obsidian crater citadel of Rikarisu, thousands of faint torches line spiraling basalt walls descending into dark volcanic fog. Cut-free slow glide toward the roofless obsidian throne dais where the towering ember-skinned demon overlord with curved cathedral-spire horns, six-fingered hands, tattered priest rope belt, and crooked iron crown stands motionless overlooking a distant mud-and-fog valley war of medieval pikes and burning rain. Deep desaturated charcoal, ember rust, antique gold #c9a26d, suffocating imperial scale. Audio: massive cathedral pipe organ chords, grinding war drums, low contrabass trombones in D Phrygian. No text, no watermark.
  ```
- **Shot 4 — Tres Destinos / Cierre en Suspenso (`0:36–0:48`):**
  ```text
  Widescreen 16:9 intimate slow-motion dark fantasy montage transition, 24fps, 50mm vintage cinema lens T1.8. Slow orbital close-up circling a single battered iron crown resting in drifting grey ash on a dark obsidian table lit by one unsteady candle flame; reflected sequentially across the tarnished iron and wet stone are three fleeting ghostly silhouettes—an immortal six-fingered hand holding a pen, a bandaged teenage hand opening a cracked golden pocket watch, and a trembling pale-grey woman's hand signing parchment with a black crow-feather quill. The candle flame suddenly gutters out into black smoke rising toward the upper frame. Audio: swelling tragic strings cutting instantaneously to silence, followed by a single dry clock tick and a ghostly distant church bell. No text, no watermark.
  ```

---

## 5. Video Promocional para TikTok / Reels / Shorts (`vid_00_promo_tiktok_9x16`) — Formato Vertical 9:16

- **Uso:** TikTok, Instagram Reels, YouTube Shorts (descubrimiento viral orgánico de novela visual *dark fantasy*).
- **Ingeniería de formato vertical (`9:16`, `1080x1920`):**
  - **Gancho inmediato (`0:00–0:02`):** Impacto visual instantáneo en el primer segundo con transformación vertical dramática y movimiento ascendente/descendente que aprovecha la altura completa del teléfono.
  - **Zonas seguras de TikTok:** Mantener la acción principal y rostros dentro del **60 % central vertical** (evitar el **22 % inferior** ocupado por descripción/audio y la **franja derecha del 15 %** ocupada por iconos de like/comentario/compartir, así como el **12 % superior** del header).
- **Estética:** Oscura, hipnótica, sin filtros baratos de edición; alto contraste táctil optimizado para pantallas OLED móviles (negros profundos `#0a0a0c` con acentos cálidos de ámbar `#c9a26d` y azul de maná que brillan sobre pantallas de teléfono).

### Prompt Maestro (Gemini / Veo — Vertical 9:16 Scroll-Stopper)

```text
Vertical 9:16 (1080x1920) dark fantasy visual novel promotional teaser optimized for mobile OLED screens, 24fps, museum-grade painterly dark-fantasy oil painting fused with crisp 35mm anamorphic cinema realism, deep obsidian blacks (#0a0a0c) and high-contrast chiaroscuro.

VERTICAL COMPOSITION & TIKTOK UI SAFE ZONES:
All critical focal subjects, faces, and symbolic props are strictly framed within the central vertical safe corridor (middle 60% height, slight left-of-center bias to stay clear of right-edge mobile UI icons and bottom caption areas). Lower fifth remains dark shadowed stone and swirling ash mist; top seventh remains dark moody sky/vaulting for clean mobile framing.

SCROLL-STOPPING VISUAL HOOK & CHOREOGRAPHY:
Opens immediately in frame 1 with an arresting vertical split-light reveal: tight medium close-up (50mm cinema lens, T1.8) of a weathered forty-year-old village priest in a worn brown wool robe standing motionless in a narrow beam of cold overhead light, clutching a wooden rosary as fine grey ash begins falling upward and downward simultaneously around his face. Within two seconds, the camera executes a smooth, dramatic vertical whip-tilt and slow push-in: as a shadow sweeps vertically across his face like a closing shutter, the priest's body transforms seamlessly into a towering ember-skinned demon overlord with dark curved cathedral-spire horns, six-fingered hands, black-and-amber glowing demonic irises, and a thin crooked iron crown—yet the exact same frayed brown priest's rope belt and burnt wooden rosary still hang incongruously across his massive chest. Behind him in deep atmospheric parallax, shattered stained-glass lancets explode silently into drifting ash flakes while a tall, silver-haired swordswoman in a dark slate-blue coat steps smoothly into the mid-ground silhouette, drawing a chipped longsword edged with cold pale blue-white wind magic.

LIGHTING, COLOR & MOBILE VISUAL IMPACT:
Rich OLED-ready low-key lighting: deep ink-black shadows, cold steel-blue rim lighting outlining horns, silver hair, and sword steel, anchored by a warm flickering antique-amber (#c9a26d) practical glow catching the rosary beads, crooked iron crown, and floating ash embers. Visible impasto oil-paint texture animated with fluid, weighty realistic motion physics—zero jitter, zero morphing artifacts.

AUDIO & SOUND DESIGN:
Immediate sub-bass drop and crisp toll of a cracked medieval bronze church bell on frame 1 to arrest attention; transitions instantly into an intense, haunting solo cello and deep pounding frame-drum rhythm (D minor Phrygian) layered with rushing volcanic wind and a sharp metallic sword draw, cutting cleanly to a chilling breath of silence and a single dry felt-piano note at the end. Strictly instrumental, no spoken voiceover, no lyrics.

STRICT CONSTRAINTS:
Strictly 9:16 vertical aspect ratio. Zero on-screen text, zero captions, zero watermarks, zero logos, zero anime cel-shading, zero neon cyberpunk colors, zero explicit gore or sexualized imagery. Tone: sinister, mesmerizing, prestigious dark fantasy.
```

### Desglose modular por planos verticales (Opcional para TikTok / Reel de 24–32 s)

- **Vertical Shot 1 — Hook 0–6 s (El Sacerdote y la Ceniza):**
  ```text
  Vertical 9:16 cinematic dark fantasy close-up, 24fps, 50mm T1.8, subject centered in upper-middle safe zone. Extreme atmospheric close-up of Eberardo de Liria, a 40-year-old weathered village priest in coarse brown wool, holding a burnt wooden rosary in dim candlelight; as fine grey ash falls slowly across his stubbled face, his warm tired eyes turn glacially empty and calculating, tiny black-and-amber rings igniting faintly in his irises. Deep obsidian background, OLED-grade chiaroscuro, painterly oil-canvas texture. Audio: single jarring toll of a detuned bronze church bell + stark low cello note. No text, no watermark.
  ```
- **Vertical Shot 2 — Hook 6–12 s (Sera — La Espada en el Puente):**
  ```text
  Vertical 9:16 dynamic low-angle dark fantasy shot, 24fps, 35mm lens, slow vertical crane rise. Framed centrally on a tall narrow stone canal bridge overlooking volcanic ash cliffs at twilight, Serafina Vhal—tall, lean, long messy silver-white hair whipping in wind, dark circles under pale grey-blue eyes, tattered slate-blue longcoat—whips her chipped-guard longsword downward through swirling pale blue-white wind magic as ash and sparks spiral upward through the vertical frame. Crisp chiaroscuro, zero anime tropes, raw tactile realism. Audio: razor-sharp solo violin staccato, metallic steel ring, wind magic gust. No text, no watermark.
  ```
- **Vertical Shot 3 — Clímax 12–18 s (Ascenso al Trono de Obsidiana):**
  ```text
  Vertical 9:16 towering low-angle architectural reveal, 24fps, 24mm lens tilting smoothly upward from dark basalt steps to an immense sky-high volcanic crater ceiling. Centered in the middle vertical axis sits the massive three-meter ember-skinned demon overlord on a worn gold-and-oak throne, cathedral-spire horns piercing pale grey smoke, wearing a priest's rope belt and crooked iron crown while pale ash drifts down from two faint moons overhead. Deep obsidian blacks, antique gold #c9a26d highlights, monumental Lovecraftian gravity. Audio: cavernous cathedral pipe organ blast with deep seismic frame-drum heartbeat. No text, no watermark.
  ```
- **Vertical Shot 4 — Cierre / Loop 18–24 s (La Corona y las Notas):**
  ```text
  Vertical 9:16 top-down / high-angle slow push-in, 24fps, 40mm lens, OLED chiaroscuro. On a pitch-black obsidian desk dusted with ash sits a crooked tarnished iron crown beside a scorched wooden rosary and an open cramped paper notebook under a single flickering candle flame (#c9a26d). A massive six-fingered ember-grey hand slowly sets a plain dark pen down on the page, and the candle flame blows out in a silent ribbon of pale grey smoke that rises seamlessly to the top of the frame for a perfect visual loop. Audio: sudden cut to silence, dry pen-click, faint ghostly church bell fading out. No text, no watermark.
  ```

---

## 6. Videos de los Finales Canónicos (Arcos 6 — Sin finales malos)

> Estos tres videos corresponden exclusivamente a los **tres finales canónicos del Arco 6** (`6-overlord.md`, `6b-heroe-victoria.md` y `6c-heroe-muerte-paz.md`). Quedan excluidos los finales malos de `7-finales-malos.md`. Cada cinemática respeta la regla fundamental de `00_biblia.md`: **en los finales oscuros no hay redención; en los finales de paz o victoria, el precio es total.**

---

### 6.1 Final Canónico Oscuro — Arco 6: «Overlord» (`vid_a6_overlord`)

- **Guion de referencia:** `guion/6-overlord.md` (Capítulos 1, 4 y 5 — *La corona*, *La eternidad*, *Ceniza y corona*).
- **Estado de ruta:** `ruta=oscura | cuerpo=vorgath | aliada=sera_demonio | humanos=esclavizados`.
- **Tono dramático:** Victoria absoluta, fría y profundamente hueca. El monstruo ganó el mundo entero, pero la inmortalidad es un espejo vacío: Sera envejece y muere, el último destello de Eberardo se apaga y el emperador inmortal queda reducido para siempre a un oficinista tomando notas en la oscuridad (*«Mañana hay cola»*).
- **BGM de referencia:** `bgm_a6_palacio_asura_corona` → `bgm_a6_eternidad_y_notas` (`50 BPM`, Re menor derivando a La menor vacío; piano apagado con reverberación infinita, chelo solo agonizante, una campana fantasmal muy lejana).

#### Prompt Maestro (Gemini / Veo — Cinemática Final Overlord 16:9)

```text
Cinematic widescreen 16:9 dark fantasy ending cutscene for a grim visual novel, titled "Ash and Crown — Overlord", 24fps, museum-grade painterly oil painting blended with haunting 35mm cinema realism, extreme low-key chiaroscuro lighting, glacial contemplative pacing.

VISUAL SEQUENCE & CAMERA CHOREOGRAPHY:
Opens on a monumental, eerily quiet wide shot inside the conquered royal throne hall of Asura (28mm anamorphic lens, slow unhurried lateral dolly): towering Gothic stained-glass windows riddled with arrow holes filter cold pale grey light across endless neat stacks of imperial parchment folders and distant kneeling silhouettes bearing faint red ink-like marks on their left wrists—orderly, numb, bureaucratic. Through a seamless, slow atmospheric cross-dissolve of drifting grey ash and passing candlelight representing centuries slipping by, the camera glides into a silent, cavernous obsidian-and-oak study at night, slowly booming down into an intimate overhead-angled close-up (50mm cinema lens, T2.0). At a vast worn gold-and-oak desk lit by a single half-melted tallow candle (#c9a26d), only the massive ember-grey shoulder, one curved cathedral-spire horn, and one elongated six-fingered hand of the immortal demon overlord are visible in deep shadow—still wearing a battered brown priest's rope belt over his dark mantle. His monstrous six-fingered hand holds a tiny, incongruous cheap modern ballpoint pen, methodically writing cramped, microscopic illegible lines on a plain cream hospital-style notepad. Arranged neatly beside the notepad on the ash-dusted wood lie a scorched wooden rosary, a broken bronze wedding ring, an antique tarnished brass queue number token, a cold untouched ceramic plate, and in the dim shadowed background on the stone wall, an old rusted longsword hanging untouched above a long-empty bed. Through a tall narrow arched window behind him, an immense map of five dark continents stretches across a quiet night sky pierced only by tiny distant orderly lights—an empire functioning smoothly forever in total solitude. His six-fingered hand pauses, briefly traces an involuntary, half-forgotten sign of the cross over the wood, then returns mechanically to writing.

LIGHTING, COLOR & ATMOSPHERE:
Suffocating Rembrandtesque chiaroscuro: a single warm 2200K candle pool (#c9a26d) fighting an ocean of cold obsidian darkness (#0a0a0c) and moonlight slate blue. Desaturated ash, charcoal, cream parchment, oxidized iron, and dying ember tones. Ultra-slow drifting dust motes and faint cold rain streaking silently down distant cracked glass.

AUDIO & SOUND DESIGN:
Glacially slow 50 BPM cosmic minimalist requiem: ultra-sparse, heavily muted felt piano playing a hollow, repeating two-note minor-second bureaucratic motif echoing into infinite dark hall reverb; a lone grieving solo cello fading slowly into thin air; one single distant ghostly bronze church bell ringing far in the past; dry soft scratch of a ballpoint pen on paper and a barely audible steady clock tick that never stops. Strictly instrumental, no vocals, no swelling climax, no redemption.

STRICT CONSTRAINTS:
Strictly no readable text, no legible handwriting, no on-screen titles, no watermarks, no logos. No villainous triumphant laughter, no fiery explosions, no bright lighting, no anime styling. Mood: infinite loneliness, entropy, hollow victory, a monster reduced to eternal paperwork.
```

#### Desglose modular por planos (Opcional para Cinemática Overlord de 30–36 s)

- **Overlord Shot A — La Corona y la Cola (`0:00–0:10`):**
  ```text
  Widescreen 16:9 dark fantasy oil-painting cinematography, 24fps, slow rigid symmetrical dolly-back (28mm anamorphic lens). Inside the ransacked cathedral throne hall of Asura with arrow-pierced stained glass, the towering ember-skinned demon overlord sits too large on a 70-kilo worn gold-and-oak throne, crooked thin iron crown resting on cathedral-spire horns, frayed priest rope belt over black ceremonial robes. At his right stands Serafina Vhal as a pale-grey horned demoness in black ceremonial armor and small iron crown, looking out with hollow joyless eyes over silent kneeling rows of human and demon courtiers stretching backward like an endless queue. Cold sterile grandeur, muted ruby-cobalt stained glass through grey ash. Audio: vast cold cathedral pipe organ in D minor with a dry mechanical felt-piano pulse. No text, no watermark.
  ```
- **Overlord Shot B — El Tiempo Devora Todo Menos el Trono (`0:10–0:22`):**
  ```text
  Widescreen 16:9 tragic intimate dark fantasy shot, 24fps, 50mm lens T1.8, agonizingly slow static-to-push-in. Inside a dim stone bedchamber during a silent snowstorm outside the arched window, an elderly 87-year-old woman with thin white hair and frail weathered hands rests peacefully still under dark wool blankets; an old rusted longsword with a chipped guard hangs unlifted on the stone wall above her. Seated motionless beside the bed in towering shadow, completely unaged after decades, the gigantic ember-skinned demon overlord holds her frail hand lightly between two immense six-fingered fingers, head bowed in silent stone stillness as snow drifts past the window. Muted silver, charcoal, faint warm hearth glow. Audio: fragile dying solo viola fading into empty cello harmonic and hushed wind. No text, no gore, no watermark.
  ```
- **Overlord Shot C — Siglos Después: Las Notas (`0:22–0:34`):**
  ```text
  Widescreen 16:9 baroque still-life dark fantasy cinema, 24fps, slow descending overhead crane shot (40mm lens T2.0). Centuries later, a single flickering candle illuminates a dark obsidian-and-oak desk: a cheap modern ballpoint pen moves mechanically in a massive six-fingered ember-grey hand, scribbling cramped illegible rows onto a cream notepad beside a burnt wooden rosary, a broken bronze ring, and a brass queue number. Far behind in the dark hall, tiny steady lights glimmer across a wall-sized map of five conquered continents under an empty night sky. Slow fade toward pitch black while the pen keeps moving. Audio: sparse 50 BPM felt-piano two-note loop, dry pen-on-paper sound, one distant ghostly church bell fading into silence. No text, no legible letters, no watermark.
  ```

---

### 6.2 Final Canónico Heroico — Arco 6b: «Héroe Victoria» (`vid_a6b_heroe_victoria`)

- **Guion de referencia:** `guion/6b-heroe-victoria.md` (Capítulos 4 y 5 — *La caída*, *La luz que cuesta*).
- **Estado de ruta:** `ruta=heroica | humanos=libres` (Ren Kagami sobrevive pagando un costo devastador; Kazuki/Vorgath, Sera, Kaede y Veyra mueren; la humanidad queda libre pero marcada para siempre).
- **Tono dramático:** *La luz que cuesta.* Ninguna fanfarria triunfal ni victoria limpia: una luz ordinaria de tarde sobre madera nueva, ceniza mezclada con tierra negra, un campo inmenso de lápidas y un fresno plantado torcido que igual intenta crecer.
- **BGM de referencia:** `bgm_a6b_luz_que_cuesta` (`66 BPM`, transición suave entre Mi menor y un Sol mayor cálido y agridulce; guitarra acústica arpegiada, piano apagado, chelo lírico, una sola campana de aldea en paz cansada).

#### Prompt Maestro (Gemini / Veo — Cinemática Final Héroe Victoria 16:9)

```text
Cinematic widescreen 16:9 bittersweet dark fantasy epilogue cutscene for a visual novel, titled "The Light That Costs", 24fps, painterly late-medieval oil painting blended with naturalistic 35mm cinema realism, soft atmospheric natural light, deeply restrained and unsentimental emotional tone.

VISUAL SEQUENCE & CAMERA CHOREOGRAPHY:
Opens on a quiet, hushed close-up (50mm cinema lens, T2.0) of a teenage boy's bandaged, scarred hands resting on dark volcanic ash inside a shattered obsidian hall as dust slowly settles back down to the floor: nestled in his palm lies a cracked antique golden pocket watch whose hands have stopped completely dead, its golden light extinguishing to dull brass. Through a gentle, luminous dissolve into cool misty morning air, the camera lifts into a sweeping, solemn crane glide (32mm anamorphic lens) across a vast frontier hillside at low late-afternoon sunset: hundreds upon hundreds of plain weathered wooden gravestones and rough fieldstones stretch in quiet rows across tall grass mixed with pale ash and tiny white wildflowers, casting long parallel shadows across the earth. Among the rows stands a single nameless wooden marker with a fresh green ash-tree branch stuck into the soil beside it. Walking small in the midground without triumph are three weary survivors: Ren Kagami—18, exhausted dark eyes, premature streaks of white hair at his temples, bandaged hands, wearing a plain faded blue tunic instead of shining armor—beside a dignified woman in a plain dark-blue travelling dress carrying a thick ledger under her arm and an aging soldier with a white moustache holding his dented helmet at his side. The camera continues rising gently over the hillside toward a half-rebuilt wooden village in the valley below, where dark ploughed earth mixes visibly with white ash and a single crooked young ash tree stands freshly planted in the village square under completely ordinary, pale warm afternoon sunlight—neither golden nor blood-red—while the colossal dark rim of the distant demon crater fades harmlessly into pale horizon haze.

LIGHTING, COLOR & ATMOSPHERE:
Naturalistic, unglamorous late-afternoon daylight (4500K–5200K warm-neutral ordinary sun breaking through thin overcast clouds) replacing the oppressive chiaroscuro of earlier war scenes. Grounded desaturated palette: soil black, pale ash white, weathered pine wood, faded blue wool tunic, wildflower ivory, muted rust-amber horizon, and the subtle quiet green of a single young ash sapling. Gentle wind rippling tall grass, drifting white pollen and faint residual ash specks.

AUDIO & SOUND DESIGN:
Tender, bittersweet 66 BPM acoustic epilogue cue transitioning gently from E minor into muted, scarred G major: intimate fingerpicked nylon/acoustic guitar and soft close-mic felt piano carrying a weary healing melody; a warm lyrical solo cello swelling gently with dignified grief; layered with soft breeze rustling through young ash leaves and three slow, unhurried tolls of a newly cast bronze village church bell ringing in open valley air. Strictly instrumental, no vocals, no drums, no triumphant heroic brass.

STRICT CONSTRAINTS:
Strictly no readable names on gravestones, no text, no titles, no watermarks, no logos. No glittering fantasy sparkles, no angelic choir triumph, no celebratory cheering crowds, no anime tropes. Mood: quiet survival, remembrance, earned ordinary daylight after catastrophe—not happiness, simply tomorrow.
```

#### Desglose modular por planos (Opcional para Cinemática Héroe Victoria de 30–36 s)

- **Héroe Shot A — El Reloj Apagado (`0:00–0:10`):**
  ```text
  Widescreen 16:9 dark fantasy cinema close-up, 24fps, 50mm vintage lens T1.8, slow subtle dolly-in. Inside a ruined, sunlit obsidian throne room where pale dust motes drift slowly downward after battle, Ren Kagami—17, messy black hair streaked prematurely white at the temples, blood dried lightly beneath his nose, hands wrapped in stained linen bandages—kneels exhausted on cracked stone. In his open palm, a tarnished antique golden pocket watch lets out its final tiny flicker of warm light and stops completely dead; beside him lies a battered longsword planted in the floor, while through shattered arches the red volcanic sky slowly washes toward pale daylight grey. Audio: faint final metallic watch-tick stopping forever, deep sigh of wind, lone hushed felt-piano chord. No text, no gore, no watermark.
  ```
- **Héroe Shot B — El Campo de las Lápidas (`0:10–0:22`):**
  ```text
  Widescreen 16:9 painterly dark-fantasy landscape cinematography, 24fps, slow majestic Steadicam lateral tracking shot (35mm anamorphic lens). A vast frontier hillside at low amber sunset filled with hundreds of plain wooden grave markers and rough stones in long quiet rows, white wildflowers pushing through dark soil and grey ash. Ren in a plain blue tunic carrying a small bucket of white lime paint, Countess Romelia with her ledger under her arm, and white-moustached General Varga holding his helmet walk slowly and silently between the graves; shadows stretch endlessly across the grass. One wooden marker has a fresh green ash branch planted beside it. Audio: 66 BPM fingerpicked acoustic guitar and grieving lyrical solo cello in E minor softening toward G major. No legible names, no text, no watermark.
  ```
- **Héroe Shot C — La Puerta y el Fresno (`0:22–0:34`):**
  ```text
  Widescreen 16:9 naturalistic oil-painting-in-motion epilogue shot, 24fps, slow ascending crane shot (28mm lens). Opens on scuffed white chalk lines of an empty summoning circle on cathedral flagstones at sunrise where two pale doves walk calmly past a small plain blue-cloth bundle tied with string; dissolves smoothly into a rising aerial view of a half-rebuilt wooden village where black ploughed fields mix with white ash and a newly planted, slightly crooked young ash tree trembles in gentle afternoon breeze beneath ordinary, quiet daylight. Far away on the horizon, the volcanic crater rests silent under drifting clouds. Audio: warm muted chamber strings and three slow, peaceful village bronze bell tolls echoing into natural wind. No text, no watermark.
  ```

---

### 6.3 Final Canónico de Paz — Arco 6c: «Héroe Muerte y Paz» (`vid_a6c_heroe_muerte_paz`)

- **Guion de referencia:** `guion/6c-heroe-muerte-paz.md` (Capítulos 3, 4 y 5 — *La puñalada despacio*, *El tratado*, *La que firma*).
- **Estado de ruta:** `ruta=paz | cuerpo=muerto | aliada=sera_muerte | humanos=libres` (Ren muere en el Paso del Lamento; Sera apuñala a Kazuki en la tienda de campaña para detener el infierno y firma el armisticio de cien años sobre las ruinas de Liria).
- **Tono dramático:** No hay ganadores. Solo cansancio, lluvia entrando por un tejado quemado, tinta negra que se corre sobre un papel firmado por una mano que tiembla y una mujer rota sobreviviendo a todos para administrar el trámite de la paz (*«Siguiente trámite»*).
- **BGM de referencia:** `bgm_a6c_tienda_punalada` → `bgm_a6c_tratado_en_liria` → `bgm_a6c_epilogo_la_que_firma` (`60 BPM`, Fa# dórico suavizándose hacia un La mayor velado; viola solista cansada, piano apagado íntimo, guitarra de nailon, chelo grave en calma herida).

#### Prompt Maestro (Gemini / Veo — Cinemática Final Paz 16:9)

```text
Cinematic widescreen 16:9 somber dark fantasy epilogue cutscene for a visual novel, titled "The One Who Signs", 24fps, intimate baroque oil painting blended with naturalistic 35mm cinema realism, deeply adult, restrained, and unsentimental tragedy.

VISUAL SEQUENCE & CAMERA CHOREOGRAPHY:
Opens inside the burned, roofless stone shell of a ruined village priest's house under soft steady grey drizzle (35mm cinema lens, T2.0, slow intimate push-in). The house's own charred wooden door has been lifted off its hinges and laid across two rough trestles to serve as a treaty table, draped with a soot-stained white linen cloth. Seated in exhausted silence across the makeshift table are weathered human coalition commanders—including Countess Romelia in a plain dark-blue wool dress with auburn hair pinned up, unsmiling—and gaunt, ash-skinned demon elders with yellow eyes; no banners, no ceremony, only wet ash and paper. In the distant misty treeline outside the collapsed wall, a lone hooded young huntress holding an old hunting bow watches silently for a heartbeat, then turns her back and vanishes into the dark trees. The camera drops smoothly to a tight, aching close-up on the center of the soot-stained door-table: a tall, lean pale-grey-skinned woman with messy silver-white hair falling forward, small black horns, deep dark circles beneath exhausted grey-blue eyes, and worn black ceremonial armor with no crown—Serafina Vhal—steadies her visibly trembling hand against the wood. Holding a black crow-feather quill, she writes an illegible signature across long wax-sealed parchment; a small drop of rain falls through the broken roof onto the page, making the black ink bloom slowly outward without anyone wiping it away. Seamless slow dissolve six months forward into quiet overcast morning light: the exact same doorway of the ruined village house—now an empty sunlit rectangle framing a green valley stubbornly regrowing over ash—where Sera sits alone on the stone threshold in a worn slate-blue coat, a closed leather commission ledger and a burnt wooden rosary resting beside her on the stone, watching distant grain carts cross an old frontier bridge in bruised, ordinary quiet.

LIGHTING, COLOR & ATMOSPHERE:
Soft, diffused overcast rain light (5800K cool slate grey) contrasting against a single warm flickering clay oil lamp (#c9a26d) on the treaty table, transitioning gently to quiet pale morning light over damp green grass and charcoal ruins. Desaturated palette: wet soot black, parchment cream, blue wax seal, slate-blue wool, luminous ash-grey skin, and stubborn muted valley green. Fine natural raindrops striking parchment and stone, faint steam rising off damp wool, stillness filled with exhaustion rather than spectacle.

AUDIO & SOUND DESIGN:
Quiet, deeply human 60 BPM chamber elegy in F# Dorian softening subtly toward veiled A major: a weathered, intimate solo viola revisiting a fragile broken motif now calmer and resigned; close-mic felt piano chords with soft hammer texture; warm sparse nylon-string guitar arpeggios; hushed low cello undertone; layered with gentle steady rain falling through a ruined roof, the delicate scratch of a crow-feather quill across heavy parchment, and distant creaking wooden cartwheels crossing a bridge. Strictly instrumental, no vocals, no percussion, no celebratory swells.

STRICT CONSTRAINTS:
Strictly no readable words or legible signatures on the treaty parchment, no on-screen titles, no watermarks, no logos. No heroic speeches, no smiling triumph, no explicit stabbing gore, no anime stylization. Mood: exhausted diplomacy, grief without witnesses, unredeemed survival, peace as quiet paperwork.
```

#### Desglose modular por planos (Opcional para Cinemática Paz de 30–36 s)

- **Paz Shot A — Después de la Tienda (`0:00–0:10`):**
  ```text
  Widescreen 16:9 devastatingly intimate dark fantasy shot, 24fps, 50mm vintage cinema lens T1.8, locked static frame with barely perceptible slow push-in. Inside a dim leather war tent at night illuminated only by a single smoking clay oil lamp (#c9a26d) over a desk covered in military maps and spilled black ink, Serafina Vhal—silver-white hair disheveled, grey-blue eyes hollow and wide, pale-grey hands trembling uncontrollably—sits collapsed against the dark canvas floor beside an overturned stool, weeping completely silently without sound as soft rain patters steadily against the tent roof. In deep blurred background shadow, an immense motionless silhouette lies still beside the desk; zero graphic blood or gore, all horror conveyed through stillness, spilled ink, and trembling hands. Audio: 54 BPM fragile solo violin and solo cello duet on the verge of breaking, single felt-piano drop, quiet rain on canvas. No text, no watermark.
  ```
- **Paz Shot B — La Firma en las Ruinas de Liria (`0:10–0:22`):**
  ```text
  Widescreen 16:9 baroque dark-fantasy chamber drama shot, 24fps, 40mm lens T2.0, slow smooth dolly descending to table height. Inside the burned roofless ruins of Liria's village house during fine grey drizzle, human leaders and ash-skinned demon elders sit in exhausted silence around a charred wooden door laid across trestles under a soot-stained white cloth. Close-up on Serafina Vhal leaning forward—no crown, small black horns, silver-white hair falling over her cheek—steadying her trembling wrist to sign a long blue-wax-sealed parchment with a black crow-feather quill; a single raindrop falls from the open sky onto the wet black ink, causing it to bloom softly as unsmiling Countess Romelia watches from across the clay lamp. Audio: austere 68 BPM viola da gamba, dry lute plucks, faint rain on parchment, scratch of quill. No readable text, no watermark.
  ```
- **Paz Shot C — Epílogo: La que Firma (`0:22–0:34`):**
  ```text
  Widescreen 16:9 contemplative dark-fantasy epilogue shot, 24fps, slow pull-back (32mm anamorphic lens). Six months later in quiet overcast morning light: through the empty doorless stone frame of the old village house, green grass grows stubbornly across dark volcanic ash in the valley below while tiny wooden grain carts cross a stone frontier bridge in the distance. Seated alone on the weathered stone threshold in a worn slate-blue longcoat, Sera—white hair lifting slightly in cool coastal wind, small black horns, quiet tired eyes—rests her now-steady hands in her lap beside a closed leather ledger and a scorched wooden rosary used as a paperweight, gazing calmly at the wide ordinary horizon without praying and without crying. Audio: 60 BPM weathered solo viola, intimate felt piano, soft nylon guitar in veiled F# Dorian / A major fading gently into natural valley wind. No text, no watermark.
  ```

---

## 7. Checklist técnico antes de generar en Gemini / Veo

- [ ] **Aspect Ratio explícito:** Confirmar `16:9` para Intro, Promo Oficial y los tres Finales 6 / 6b / 6c; confirmar `9:16` para el Promo de TikTok.
- [ ] **Sin texto embebido:** Nunca pedir títulos ni subtítulos al generador de video; superponer el logotipo *Ceniza y Corona*, fechas y subtítulos en postproducción limpia (DaVinci Resolve / FFmpeg) usando la paleta oficial (`#ffffff`, acento `#c9a26d`, fondo `#0a0a0c`).
- [ ] **Sincronización musical:** Si se ensamblan los **Shots modulares**, exportar los clips de Veo con audio ambiente reducido (`-24 LUFS`) y montar encima las pistas maestras generadas desde `guion/00_musica_bgm.md` (`-14 LUFS` en tráilers, `-16 LUFS` en cinemáticas integradas).
- [ ] **Coherencia de personajes:** Cuando Gemini permita *image-to-video* o imágenes de referencia (*Ingredients to Video*), adjuntar los sprites aprobados de `guion/render/mds/00-personajes-fg/` (`fg-eberardo.md`, `fg-kazuki_en_vorgath.md`, `fg-sera.md`, `fg-sera_demonio.md`, `fg-ren.md`, `fg-romelia.md`) junto al prompt correspondiente.
