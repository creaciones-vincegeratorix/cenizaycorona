# Biblia Sonora y Prompts de Música BGM — «Ceniza y Corona»

Catálogo completo de **48 pistas de música de fondo (BGM)** diseñadas por arco y por escenografía para la novela visual *Ceniza y Corona*. Cada pista incluye su mapeo exacto a las escenas del guion (`game/scripts/arco_*`), especificaciones técnicas y un **prompt detallado listo para copiar y pegar en Gemini** (generación de audio / Lyria).

---

## 1. Guía de uso con Gemini

1. **Idioma de los prompts:** Los prompts listos para copiar están redactados en **inglés musical técnico**, ya que los modelos de generación de audio de Gemini (Lyria / Music Generation) responden con mayor precisión a términos de instrumentación, articulación (*sul ponticello*, *felt piano*, *pizzicato*, *hurdy-gurdy*, *duduk*), modos armónicos y mezcla espacial en inglés. Toda la documentación, intención dramática y mapeo narrativo está en español.
2. **Consistencia entre pistas:** Si generas varias pistas en una misma sesión de Gemini, pega primero la sección **Identidad sonora global** como contexto de proyecto y luego solicita cada pista una por una usando su bloque de prompt.
3. **Regla de lectura (Novela Visual):** Todas las pistas están diseñadas para **convivir con texto largo en pantalla**: rango medio despejado, sin voces con letra, sin picos súbitos agresivos (salvo en combates/clímax) y preparadas para reproducirse en bucle continuo (*seamless loop*).
4. **Formato e integración en Ren'Py:** Guardar los audios convertidos en `game/audio/bgm/<id>.ogg` (44.1 kHz o 48 kHz, estéreo, normalizados alrededor de **-16 LUFS** para BGM ambiental y **-14 LUFS** para combate/clímax). En Ren'Py:
   ```renpy
   play music "audio/bgm/bgm_a0_celda_y_tramites.ogg" fadeout 1.5 fadein 1.5
   ```

---

## 2. Identidad sonora global («Biblia Musical»)

- **Estética general:** Fusión de **dark fantasy camerística y medieval tardía** (cuerdas graves, laúd, zanfona, viola da gamba, órgano de tubos), **minimalismo clínico japonés** (para el Arco 0 y los ecos burocráticos del protagonista) y **horror cósmico orgánico** (drones subgraves, metales frotados, percusión ritual y flautas étnicas ásperas para el Continente Demoníaco).
- **Lo que se evita siempre:** Fanfarrias heroicas limpias de Hollywood, baterías pop/rock modernas, sintetizadores EDM brillantes, coros épicos azucarados o melodías románticas de anime convencional. Incluso la esperanza suena cansada, costosa y marcada por la ceniza.

### Leitmotivs recurrentes

| Leitmotiv | Identidad musical | Personaje / Tema |
|---|---|---|
| **Motivo del Trámite** | Pulso mecánico discreto, intervalo de segunda menor descendente en piano apagado o *pizzicato* seco | Kazuki Tōdō, la burocracia del mal, las listas y notas |
| **Motivo de la Campana Rota** | Campana de iglesia grave con armónico ligeramente desafinado + acorde sacro en cuarta suspendida | Eberardo de Liria, la fe prestada, los reflejos del cuerpo |
| **Motivo de la Espada y el Viento** | Frase frágil de viola o chelo en modo dórico que se corta antes de resolver + ráfaga sutil de viento/cuerda | Serafina «Sera» Vhal, ternura herida, violencia precisa |
| **Motivo del Cráter y el Hambre** | Quinta vacía muy grave en contrabajos/órgano + pulso lento como un latido subterráneo | Continente Demoníaco, Devorar, Vorgath, Transposición |
| **Motivo de la Luz que Cuesta** | Trompa o guitarra acústica en modo mixolidio/eólico agridulce, noble pero exhausta | Ren Kagami, la Coalición, la paz que exige un precio total |

---

## 3. Índice maestro de pistas (48 BGM)

| Arco | Pistas | IDs |
|---|---|---|
| **Sistema / Menú** | 2 | `bgm_00_menu_ceniza_y_corona`, `bgm_00_silencio_tenso` |
| **Arco 0 — Introducción** | 4 | `bgm_a0_celda_y_tramites`, `bgm_a0_tokio_viajero`, `bgm_a0_corredor_y_horca`, `bgm_a0_el_umbral` |
| **Arco 1 — Un nuevo mundo** | 5 | `bgm_a1_camino_y_ermita`, `bgm_a1_casa_de_liria`, `bgm_a1_noche_y_silencio`, `bgm_a1_la_campana_aldea`, `bgm_a1_huida_brumalbajo` |
| **Arco 2 — Escape** | 5 | `bgm_a2_valle_y_vado`, `bgm_a2_ashwick_mercado`, `bgm_a2_gremio_y_taberna`, `bgm_a2_el_garm_caza`, `bgm_a2_camino_salinas` |
| **Arco 3 — Continente Demoníaco** | 6 | `bgm_a3_zanto_y_cruce_mar`, `bgm_a3_puerto_viento_puente`, `bgm_a3_salvamento_sera`, `bgm_a3_cueva_pasado_sera`, `bgm_a3_carretera_ceniza_tierras`, `bgm_a3_primer_banquete_ojos` |
| **Arco 4 — Señor Demonio** | 5 | `bgm_a4_llanuras_gaslow_duelos`, `bgm_a4_crater_rikarisu`, `bgm_a4_corte_de_vorgath`, `bgm_a4_la_punalada_transposicion`, `bgm_a4_amantes_de_ceniza` |
| **Arco 5 — Guerra** | 6 | `bgm_a5_consejo_contabilidad`, `bgm_a5_primera_aldea_ocupacion`, `bgm_a5_millishion_coalicion`, `bgm_a5_romelia_logistica`, `bgm_a5_batalla_brumalbajo`, `bgm_a5_fortaleza_piedra_nieve` |
| **Arco 6 — Overlord** | 3 | `bgm_a6_palacio_asura_corona`, `bgm_a6_resistencia_y_sombra`, `bgm_a6_eternidad_y_notas` |
| **Arco 6b — Héroe Victoria** | 5 | `bgm_a6b_convocacion_catedral`, `bgm_a6b_cuartel_y_sabia`, `bgm_a6b_campana_tarem_desfiladero`, `bgm_a6b_asalto_trono_final`, `bgm_a6b_luz_que_cuesta` |
| **Arco 6c — Héroe Muerte y Paz** | 4 | `bgm_a6c_paso_del_lamento`, `bgm_a6c_tienda_punalada`, `bgm_a6c_tratado_en_liria`, `bgm_a6c_epilogo_la_que_firma` |
| **Arco 7 — Finales Malos** | 3 | `bgm_a7_cadalso_y_jaula`, `bgm_a7_barranco_y_crater_fin`, `bgm_a7_locura_dos_voces` |

---

## Sistema y Menú Principal

### 0.1 `bgm_00_menu_ceniza_y_corona` — Menú Principal («Ceniza y Corona»)
- **Archivo:** `game/audio/bgm/bgm_00_menu_ceniza_y_corona.ogg`
- **Escenografía:** Pantalla de título, créditos y pantalla de cierre.
- **Ficha:** 64 BPM · Re menor (D Aeolian / Phrygian) · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Trámite + Campana Rota + Cráter.
- **Intención dramática:** Presentar de inmediato el alma de la obra: solemnidad fúnebre, un trono frío y una fe corrompida. Debe enganchar con un tema memorable en chelo solo que se hunde lentamente en un órgano oscuro y una campana lejana.

```text
Create a haunting, solemn dark fantasy visual novel main theme titled "Ash and Crown".
Tempo: slow 64 BPM in D minor with subtle Phrygian inflections.
Instrumentation: a deeply expressive solo cello playing a stark, mournful, unforgettable descending motif; sparse muted felt piano notes acting like a cold bureaucratic pulse; a distant weathered church bell tolling once every eight bars; a low pipe organ pedal tone and dark chamber strings (violas and contrabasses) swelling gradually in the background.
Mood & texture: cold, tragic, majestic yet hollow, steeped in guilt, ash, and corrupted sanctity. Dusty cathedral acoustics with long dark reverb and intimate close-mic string bow texture.
Structure: starts sparse with solo cello and low organ drone, builds gently in the middle with melancholic string harmonies and subtle deep frame drum heartbeat, then strips back down for a seamless loop.
Constraints: strictly instrumental, no vocals, no lyrics, no modern drums, no bright heroic brass, no uplifting resolution. Designed as atmospheric background music that leaves midrange space clear for menu UI and reading.
```

### 0.2 `bgm_00_silencio_tenso` — Decisiones Críticas y Cortes a Negro
- **Archivo:** `game/audio/bgm/bgm_00_silencio_tenso.ogg`
- **Escenografía:** Pantallas de decisiones irreversibles, monólogos de culpa extrema y transiciones de horror contenido en cualquier arco.
- **Ficha:** 52 BPM · Sin centro tonal claro (bordón en Do#) · 2:00 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite.
- **Intención dramática:** Un «silencio con peso». Acompaña los momentos donde el guion se corta a negro o exige una decisión moralmente terrible sin melodrama barato.

```text
Create a minimalist psychological horror dark ambient cue designed for critical moral decisions in a dark visual novel.
Tempo: very slow 52 BPM, almost arrhythmic.
Instrumentation: an ultra-low sub-bass bow drone on contrabass, subtle muted heartbeat-like thump on a heavily dampened bass drum, faint bowed metallic resonance, and occasional dry clock-like wooden ticks buried deep in the stereo field.
Mood & texture: claustrophobic, cold, clinical, suffocating stillness, heavy dread without jump scares. Very restrained dynamics, dark matte soundstage with minimal high frequencies.
Structure: flat, hypnotic, seamless loop with micro-variations in texture and bow pressure so it never feels repetitive during long reading passages.
Constraints: strictly instrumental, no vocals, no melody, no sudden loud stingers, no horror clichés or screeching violins.
```

---

## Arco 0 — Introducción (`0-introduccion.md`)

### 0.3 `bgm_a0_celda_y_tramites` — Celda número 4, Oficina de Trámites y Comisaría
- **Archivo:** `game/audio/bgm/bgm_a0_celda_y_tramites.ogg`
- **Escenografía:** Celda n.º 4 de Tokio, pasillo B de trámites, sala de visitas con cristal, sala de identificación policial (`a0_e1_1`, `a0_e1_2`, `a0_e1_3`, `a0_e1_4`, `a0_e2_3`, `a0_e2_4`).
- **Ficha:** 60 BPM · La menor / neutro · 2:30 min · Loop: Sí · Intensidad: 1/5 · Leitmotivs: Trámite.
- **Intención dramática:** Luz fluorescente perpetua, olor a desinfectante de pino y tiempo atascado. Minimalismo clínico japonés donde el horror es administrativo, frío y obsesivo.

```text
Create a cold, clinical Japanese psychological drama ambient BGM set in a Tokyo detention cell and gray bureaucratic waiting room.
Tempo: steady 60 BPM (exactly like a wall clock).
Instrumentation: a faint musicalized 60Hz fluorescent hum blended into a warm-gray analog synth pad, a heavily muted upright felt piano playing sparse, detached two-note minor-second motifs, tiny dry mechanical ticks resembling a distant office clock, and subtle low cello harmonics held like sterile air.
Mood & texture: numb, fluorescent, alienated, obsessive, dry, emotionally empty, bureaucratic purgatory. Tight institutional room reverb (concrete and acrylic glass feel).
Structure: cyclical and hypnotic seamless loop; nothing resolves, mirroring days that all look the same.
Constraints: strictly instrumental, no vocals, no drums, no sentimental cinema strings, no warm emotional swells. Keep volume and midrange very unobtrusive for dense first-person monologue.
```

### 0.4 `bgm_a0_tokio_viajero` — El Tren de las 7:42 y el Apartamento en Kita
- **Archivo:** `game/audio/bgm/bgm_a0_tokio_viajero.ogg`
- **Escenografía:** Vagón de metro en hora punta (flashback) y cocina amarilla del apartamento en Kita a las 2:40 a. m. (`a0_e2_1`, `a0_e2_2`).
- **Ficha:** 76 BPM · Fa menor · 2:20 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite.
- **Intención dramática:** La banalidad urbana de Tokio que oculta a un depredador cotidiano. Pulso rítmico hipnótico de vagón de tren filtrado por una melancolía sucia y enferma.

```text
Create a gritty, nocturnal Japanese urban ambient track for a visual novel flashback set on a 7:42 AM Tokyo commuter train and a dim Kita apartment at 2:40 AM.
Tempo: hypnotic 76 BPM in F minor.
Instrumentation: a soft, muffled percussive pulse mimicking distant rhythmic train rails (filtered brush noise and low muted bass throb), a murky detuned electric piano (Wurlitzer/Rhodes) playing sparse unresolved minor ninth chords, a dry upright bass playing slow single notes, and subtle vinyl-like room hiss and sodium-vapor atmosphere.
Mood & texture: alienated, weary, quietly sinister beneath ordinary city routine, fluorescent-and-yellow-lamp solitude. Cinematic 35mm neo-noir Japanese thriller tone.
Structure: steady hypnotic seamless loop with gentle swells of low muted strings suggesting creeping dread beneath mundane life.
Constraints: strictly instrumental, no vocals, no lo-fi hip-hop beats, no cozy jazz vibes, no snare grooves. Must feel uneasy and hollowed out, not relaxing.
```

### 0.5 `bgm_a0_corredor_y_horca` — El Corredor de la Muerte y la Sala de Ejecución
- **Archivo:** `game/audio/bgm/bgm_a0_corredor_y_horca.ogg`
- **Escenografía:** Pabellón de la muerte a las 7:00 a. m., la sala blanca con la soga y el altar budista, la trampilla (`a0_e3_1`, `a0_e3_2`, `a0_e3_3`).
- **Ficha:** 50 BPM · Mi menor / Locrio · 2:30 min · Loop: Sí (tensión sostenida) · Intensidad: 3/5 · Leitmotivs: Trámite.
- **Intención dramática:** Limpieza impecable, olor a lejía y cera, y un procedimiento estatal implacable. Un único toque de campanilla japonesa *orin* entre silencios gélidos y cuerdas tensas como una cuerda al límite.

```text
Create a stark, chilling procedural funeral-tension ambient piece set in a spotless Japanese death row corridor and execution chamber.
Tempo: glacially slow 50 BPM in E minor / Locrian.
Instrumentation: very low sustained contrabass and bass clarinet drones, a single resonant Japanese Buddhist bronze singing bowl (orin) struck sparsely every 16 seconds and allowed to decay into cold white silence, slow dissonant clusters on muted chamber strings creeping upward by semitones, and a barely audible muffled pulse like footsteps on waxed linoleum.
Mood & texture: sterile, inescapable, solemn, cold white light with no shadows, procedural dread without melodrama.
Structure: slow inexorable build of tension that plateaus in an unbearable suspended hush, engineered for a seamless loop.
Constraints: strictly instrumental, no vocals, no dramatic Hollywood brass hits, no heavy percussion, no emotional weeping melody.
```

### 0.6 `bgm_a0_el_umbral` — El Quirófano del Otro Mundo
- **Archivo:** `game/audio/bgm/bgm_a0_el_umbral.ogg`
- **Escenografía:** El umbral entre la muerte en Tokio y el despertar en otro mundo: latidos, campana de iglesia profunda, murmullo de otra lengua (`a0_e4_1`).
- **Ficha:** 58 BPM · Re menor · 2:15 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Campana Rota + Trámite.
- **Intención dramática:** Bisagra sonora de toda la novela. El sonido clínico moderno se disuelve en reverberación de piedra, magia sagrada extraña y el primer tañido profundo del mundo medieval.

```text
Create a surreal, otherworldly dark ambient transition track bridging modern clinical death and a grim medieval fantasy world.
Tempo: slow floating 58 BPM in D minor.
Instrumentation: begins with a faint fading sinusoidal pulse like a dying hospital monitor dissolving into a deep, resonant medieval bronze church bell heard from far away; layered with shimmering dark glass harmonica overtones (representing alien mana), a low cavernous pipe organ swell, bowed waterphone textures, and a distant wordless ethereal dark choir pad buried deep in stone reverb.
Mood & texture: liminal, uncanny, hypnotic, awe mixed with nausea, crossing a threshold into a stolen body.
Structure: evolving atmospheric swell that settles into a haunting, resonant seamless loop.
Constraints: strictly instrumental (any choir texture must be purely wordless, distant, and pad-like), no drums, no sci-fi synths, no bright angelic harps.
```

---

## Arco 1 — Un nuevo mundo (`1-un-nuevo-mundo.md`)

### 1.1 `bgm_a1_camino_y_ermita` — Orilla del Camino, Carretera de Valdoria y la Ermita
- **Archivo:** `game/audio/bgm/bgm_a1_camino_y_ermita.ogg`
- **Escenografía:** Habitación de adobe del despertar, carretera bajo sol blanco, el pozo del espejo de bronce y las ermitas de piedra (`a1_e1_1`–`a1_e1_5`, `a1_e2_1`–`a1_e2_5`).
- **Ficha:** 70 BPM · Re dórico · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Campana Rota.
- **Intención dramática:** Extrañamiento absoluto de caminar dentro de un cuerpo ajeno que reza y bendice por reflejo. Música medieval rural apagada, bella a medias y ligeramente fuera de eje.

```text
Create an uncanny, muted late-medieval European chamber folk BGM for a dark isekai visual novel, depicting a misty rural road, stone wayside shrines, and waking up inside a stranger's body.
Tempo: walking pace 70 BPM in D Dorian.
Instrumentation: a gut-string medieval lute playing a dry, slightly detached arpeggio; a solo viola da gamba holding mournful, slightly detuned double-stops; sparse wooden recorder notes echoing faintly like memory; and a soft low drone from a small pump organ / harmonium evoking a humble village chapel.
Mood & texture: disoriented, chilly white sunlight, damp straw and incense, eerie restraint, feeling like an impostor wearing a good priest's skin. Intimate organic wood-and-stone acoustics.
Structure: gentle cyclical folk-chamber seamless loop with subtle harmonic twists that feel slightly "off".
Constraints: strictly instrumental, no vocals, no cheerful tavern rhythm, no Celtic dance energy, no lush modern orchestral strings.
```

### 1.2 `bgm_a1_casa_de_liria` — La Casa del Cura en Liria
- **Archivo:** `game/audio/bgm/bgm_a1_casa_de_liria.ogg`
- **Escenografía:** Patio con higuera, mesa de la cena con Mara, Luz y Elena, desván con el diario de Eberardo, rutina doméstica (`a1_e3_1`–`a1_e3_5`, `a1_e4_1`).
- **Ficha:** 66 BPM · Sol menor · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Campana Rota + Trámite.
- **Intención dramática:** Doméstica, pobre y repetitiva como el agua en un canal o un reloj de arena. A simple vista es vida de familia campesina; por debajo late una podredumbre silenciosa.

```text
Create a quiet, unsettling domestic medieval chamber piece set in a humble stone-and-adobe village priest's house during evening supper and monotonous daily routine.
Tempo: slow, steady 66 BPM in G minor.
Instrumentation: an intimate acoustic nylon/gut-string guitar or baroque lute repeating a gentle but worn-out lullaby-like pattern, a warm yet weary solo cello playing sparse counter-notes, a soft wooden bowed psaltery or faint music-box-like harp chime, and a subtle low bass note that lingers slightly too long on dissonant intervals.
Mood & texture: bittersweet domesticity slowly rotting from within, candlelit warmth tainted by unease, ticking hourglass monotony, quiet claustrophobia.
Structure: understated, delicate seamless loop where the pleasant acoustic surface occasionally darkens through a flattened second or minor-sixth shift.
Constraints: strictly instrumental, no vocals, no percussion, no overtly scary horror effects—the dread must stay hidden beneath everyday quietness.
```

### 1.3 `bgm_a1_noche_y_silencio` — La Noche del Cuarto y el Testimonio
- **Archivo:** `game/audio/bgm/bgm_a1_noche_y_silencio.ogg`
- **Escenografía:** La noche del horror fuera de escena (corte a negro), el silencio denso de la mañana siguiente, Elena en el establo, la confrontación en la puerta (`a1_e4_2`–`a1_e4_6`).
- **Ficha:** 48 BPM · Do menor / atonal · 2:15 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite.
- **Intención dramática:** El horror doméstico más helado de la historia. Sin gritos ni violencia musical: solo peso, silencio espeso, aire que huele a cera y fruta podrida, y la constatación irreparable de lo ocurrido.

```text
Create a deeply disturbing, ultra-minimalist psychological dread cue for the aftermath of an off-screen atrocity inside a silent rural house.
Tempo: motionless 48 BPM, free-floating.
Instrumentation: high fragile violin harmonics played sul ponticello (icy, glassy bow scrape near the bridge), a deep hollow contrabass drone breathing slowly, occasional lonely damped harp plucks that ring into dead air, and very faint nocturnal room resonance.
Mood & texture: numb shock, suffocating silence with weight and texture, wax and cold moonlight, moral revulsion, broken stillness.
Structure: sparse, skeletal seamless loop built around negative space and uncomfortable pauses.
Constraints: strictly instrumental, no vocals, no percussion, no sudden loud stingers, no gothic organ clichés, no melodrama.
```

### 1.4 `bgm_a1_la_campana_aldea` — La Campana de la Parroquia y la Aldea en Armas
- **Archivo:** `game/audio/bgm/bgm_a1_la_campana_aldea.ogg`
- **Escenografía:** La plaza de Liria junto al pozo, vecinos con horcas y perros, Old Marta, el capitán Duran y el umbral al mediodía (`a1_e5_1`–`a1_e5_3`).
- **Ficha:** 78 BPM · La menor · 2:20 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Campana Rota.
- **Intención dramática:** La aldea despierta para linchar o arrestar al cura. Campana de bronce implacable, tambor de madera seco y cuerdas tensas de cerco rural.

```text
Create a grim, tense medieval standoff BGM depicting an angry rural village gathering with pitchforks and hounds around a priest's house under harsh midday light.
Tempo: taut, marching 78 BPM in A minor.
Instrumentation: a heavy weathered parish bronze bell tolling unevenly in the distance, a dry taut snare-less medieval frame drum and deep bodhran pounding a steady ominous pulse, aggressive low cellos and contrabasses playing a tight repeating ostinato, and anxious scraping violas building encirclement tension.
Mood & texture: harsh daylight confrontation, village mob justice, cornered predator, iron and dust, suffocating pressure before violence erupts.
Structure: steady relentless rhythmic tension loop that keeps pressure high without exploding into full symphonic war.
Constraints: strictly instrumental, no vocals, no heroic brass, no cinematic action synth percussion.
```

### 1.5 `bgm_a1_huida_brumalbajo` — La Huida por el Bosque de Brumalbajo
- **Archivo:** `game/audio/bgm/bgm_a1_huida_brumalbajo.ogg`
- **Escenografía:** Salto por el tejado y el corral, fuga a pie o en el caballo de Elena por el bosque nocturno de robles y barro (`a1_e6_1`, `a1_e6_2`, `a1_e6_3`).
- **Ficha:** 126 BPM · Mi menor · 2:15 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Trámite.
- **Intención dramática:** Fuga desesperada, respiración contada en pasos y latidos entre ramas y barro. Urgente, sucia y terrenal.

```text
Create an urgent, gritty nocturnal chase BGM set in a muddy medieval oak forest during a desperate escape from village guards.
Tempo: driving 126 BPM in E minor.
Instrumentation: fast tight spiccato cellos and violas creating a breathless running ostinato, earthy hand-played frame drums, wooden percussion and low pounding war-toms echoing like hooves and footsteps, a breathy dark wooden flute playing sharp fragmented minor phrases, and raspy hurdy-gurdy drone bursts.
Mood & texture: breathless panic, cold night air, snapping branches, mud and adrenaline, hunted animal fleeing through darkness. Raw acoustic dark fantasy sound.
Structure: high-momentum driving seamless loop with brief tense drops for breath before surging back.
Constraints: strictly instrumental, no vocals, no modern electronic drums, no triumphant adventure melody.
```

---

## Arco 2 — Escape (`2-escape.md`)

### 2.1 `bgm_a2_valle_y_vado` — El Valle de Brumalbajo, el Vado y la Ermita en Ruinas
- **Archivo:** `game/audio/bgm/bgm_a2_valle_y_vado.ogg`
- **Escenografía:** Alba con niebla en Brumalbajo, el río y el sauce desmochado, la capilla sin tejado con Duran, el hayedo y el cartel de búsqueda (`a2_e1_1`–`a2_e1_6`).
- **Ficha:** 72 BPM · Do# menor / Dórico · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Campana Rota.
- **Intención dramática:** Persecución silenciosa a través de la niebla y el agua helada. Paranoia, supervivencia fría y sigilo constante.

```text
Create a stealthy, tense medieval wilderness BGM for a fugitive crossing a foggy valley, cold river ford, and ruined stone chapel while hunted by patrols.
Tempo: cautious 72 BPM in C# minor / Dorian.
Instrumentation: dry muted contrabass pizzicato walking like careful footsteps, damp misty string drones, sparse plucked lute harmonics, faint distant horn-like low woodwind (bassoon or dark duduk) suggesting hunters far away in the fog, and subtle organic water/wind-like brushed cymbal swells.
Mood & texture: foggy dawn, wet grass and mud, cold river water, constant paranoia, quiet survival tension.
Structure: stealthy, understated seamless loop that alternates between frozen stillness and cautious movement.
Constraints: strictly instrumental, no vocals, no loud drums, no sweeping fantasy travel themes.
```

### 2.2 `bgm_a2_ashwick_mercado` — Ashwick: La Muralla y el Mercado de Esclavos
- **Archivo:** `game/audio/bgm/bgm_a2_ashwick_mercado.ogg`
- **Escenografía:** Puerta de Ashwick, mercado de esclavos, plaza empedrada, callejones, patio de Corvin, taberna del camino y Puerto Ceniza (`a2_e2_1`–`a2_e2_5`, `a2_e2_7`, `a2_e6_1`, `a2_e6_4`).
- **Ficha:** 88 BPM · Re menor armónica / Frigia · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Trámite.
- **Intención dramática:** Ciudad fronteriza sin rey: barro, monedas, corrales de madera, cuero y cinismo comercial. Rítmica sucia, terrosa y sin glamour.

```text
Create a gritty, cynical medieval border-town BGM set in Ashwick, a lawless trade city with a slave market, muddy alleys, and mercenaries.
Tempo: heavy trudging 88 BPM in D harmonic minor / Phrygian.
Instrumentation: a rough, gritty hurdy-gurdy drone, dry plucked oud and medieval lute playing a crooked minor riff, earthy hand percussion (frame drum, darabuka, subtle metallic clinks like coins and shackles), and a cynical low bassoon and bowed cello carrying a weary, unsentimental melody.
Mood & texture: dusty, corrupt, mercantile, smelling of leather, sweat, and iron; bustling yet oppressive and cruel. Dark medieval realism.
Structure: grounded, slightly crooked rhythmic seamless loop that works under street dialogue and shady negotiations.
Constraints: strictly instrumental, no vocals, no lively Renaissance-faire cheerfulness, no comical tavern bounce.
```

### 2.3 `bgm_a2_gremio_y_taberna` — El Gremio de Aventureros y *El Grifo Roto*
- **Archivo:** `game/audio/bgm/bgm_a2_gremio_y_taberna.ogg`
- **Escenografía:** *El Grifo Roto*, almacén del Gremio, tablón de recompensas, enfermería, trastienda de Dagna, calle nocturna con antorchas, casa del noble y campamento de campaña (`a2_e2_6`, `a2_e3_1`–`a2_e3_7`, `a2_e5_1`–`a2_e5_5`).
- **Ficha:** 80 BPM · La menor · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite.
- **Intención dramática:** Un gremio que no es de héroes, sino de gente pobre que cobra por matar o morir. Madera vieja, cerveza agria, cuentas en libretas y desconfianza nocturna.

```text
Create a dim, weary dark-fantasy tavern and mercenary guildhall BGM, smelling of stale beer, sawdust, old leather, and lamp oil.
Tempo: languid, gritty 80 BPM in A minor (3/4 or slow 6/8 sway).
Instrumentation: a weathered solo fiddle/viola playing a world-weary, unsentimental folk tune with rough bow hair; a low acoustic lute and plucked double bass providing a sparse dark waltz pulse; faint wooden floorboard-like low drum taps; and quiet melancholic accordion or concertina chords held in the shadows.
Mood & texture: smoky, cynical, exhausted, seedy backroom intrigue, dark mercenary realism—subverting cheerful fantasy guild themes into something tired and dangerous.
Structure: smoky, unobtrusive seamless loop ideal for long guild negotiations and night conversations.
Constraints: strictly instrumental, no vocals, no drinking-song joy, no bright Irish jig energy, no modern instruments.
```

### 2.4 `bgm_a2_el_garm_caza` — El Ataque del Garm y el Primer Acto de Devorar
- **Archivo:** `game/audio/bgm/bgm_a2_el_garm_caza.ogg`
- **Escenografía:** Silencio súbito en el mercado al mediodía, ataque de la bestia Garm entre puestos de pescado, huida o acto visceral de devorar el corazón (`a2_e4_1`–`a2_e4_5`).
- **Ficha:** 138 BPM · Do menor / Frigio · 2:15 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Cráter y Hambre.
- **Intención dramática:** Caos bestial y terror crudo. Sangre, pescado podrido y el primer despertar del hambre demoníaca en un cuerpo humano.

```text
Create a ferocious, primal dark-fantasy monster attack battle BGM depicting a savage beast rampaging through a crowded medieval market and a grotesque forbidden ritual act.
Tempo: aggressive 138 BPM in C Phrygian.
Instrumentation: thunderous primal war drums and taiko percussion mixed with raw bone/wood hits, snarling low brass (contrabass trombones and tubas) playing brutal rhythmic stabs and downward glissandos, ferocious detuned cellos and violins sawing harsh rhythmic figures, and an unsettling sub-bass growl underneath.
Mood & texture: visceral panic, blood and iron, predatory hunger, chaotic raw violence without any heroic sheen.
Structure: relentless, high-intensity battle seamless loop with a brief terrifying breathing pocket of dark pulsing bass before slamming back in.
Constraints: strictly instrumental, no vocals, no electric guitar metal clichés, no heroic brass fanfares, no clean epic movie-trailer polish.
```

### 2.5 `bgm_a2_camino_salinas` — El Camino de las Salinas bajo Luna Nueva
- **Archivo:** `game/audio/bgm/bgm_a2_camino_salinas.ogg`
- **Escenografía:** Puerta sur de Ashwick, llanura blanca de las salinas de noche sin luna, huida definitiva hacia el puerto (`a2_e5_6`, `a2_e6_3`).
- **Ficha:** 62 BPM · Si menor · 2:20 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite.
- **Intención dramática:** Viento que huele a sal y lejía, paisaje blanco sin sombra. Soledad helada de quien ya dejó atrás el mundo humano para siempre.

```text
Create a desolate, wind-swept nocturnal journey BGM set on white salt flats under a moonless sky.
Tempo: slow 62 BPM in B minor.
Instrumentation: thin icy string pads blending into cold dry nocturnal wind textures, a solitary baroque guitar or lute playing sparse ringing notes with long cold reverb, deep bowed contrabass notes moving glacially every few bars, and faint metallic chime harmonics like salt crystals in the night air.
Mood & texture: bleak, vast, cold, unsentimental exile, crossing a point of no return under a pitch-black sky.
Structure: open, spacious seamless loop with hypnotic minimalist phrasing.
Constraints: strictly instrumental, no vocals, no percussion, no warm romantic chords.
```

---

## Arco 3 — Viaje al Continente Demoníaco (`3-viaje-al-continente-demoniaco.md`)

### 3.1 `bgm_a3_zanto_y_cruce_mar` — Puerto Zanto y el Cruce del Mar Negro
- **Archivo:** `game/audio/bgm/bgm_a3_zanto_y_cruce_mar.ogg`
- **Escenografía:** Muelle de Zanto bajo el sol, muelle secreto de las jaulas y la travesía donde el mar azul de Milis se vuelve negro y denso de maná (`a3_e1_1`, `a3_e1_2`, `a3_e1_3`).
- **Ficha:** 68 BPM · Mi menor (6/8) · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Cráter y Hambre.
- **Intención dramática:** Brea, sal, esclavos en cajas y olas negras con olor a maná espeso. Balanceo marítimo lento y fatalista, lejos de cualquier épica pirata.

```text
Create a heavy, oppressive dark maritime BGM depicting a grim contraband cargo ship crossing from a bright human port into a pitch-black, mana-choked demon sea.
Tempo: slow swaying 68 BPM in 6/8 time, E minor.
Instrumentation: deep resonant cellos and contrabasses rolling like dark ocean swells, a weathered low accordion / concertina playing a bleak sea-worn minor motif, creaking wooden hull-like percussion (low damped frame drum and muted woodblock), and an increasingly eerie glass-like low drone representing thick oceanic mana.
Mood & texture: salty, claustrophobic below-deck gloom, lead-gray horizon, heavy foreboding, dark seafaring realism.
Structure: rocking, hypnotic 6/8 seamless loop that subtly grows denser and darker as if sailing into deeper black water.
Constraints: strictly instrumental, no vocals, no pirate shanty cheerfulness, no swashbuckling adventure brass.
```

### 3.2 `bgm_a3_puerto_viento_puente` — Puerto Viento y la Mujer del Puente
- **Archivo:** `game/audio/bgm/bgm_a3_puerto_viento_puente.ogg`
- **Escenografía:** Bahía de ceniza y muelles de hueso de Puerto Viento, el puente de piedra del canal donde aparece Sera y el descanso exhausto tras la pelea (`a3_e1_4`, `a3_e2_1`, `a3_e3_3`).
- **Ficha:** 64 BPM · Fa# menor / Dórico · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Espada y Viento.
- **Intención dramática:** Primera presentación musical de Serafina «Sera» Vhal y de la costa demoníaca. Acantilados de ceniza, cuervos de tres ojos y una mujer rota sentada con una espada sobre las rodillas.

```text
Create a melancholic, arid gothic dark-fantasy BGM set on a stone canal bridge in a harsh ash-cliff port city, introducing a broken, lonely swordswoman.
Tempo: slow 64 BPM in F# Dorian.
Instrumentation: a haunting solo viola introducing a fragile, jaggedly beautiful melody that trails off unresolved; sparse metallic-string acoustic guitar or dark bouzouki arpeggios echoing across stone walls; soft coastal ash-wind drone; and warm-yet-hollow cello chords underneath.
Mood & texture: desolate, windswept, ash and black water, dignified ruin, quiet depression and razor-sharp readiness coiled beneath stillness.
Structure: evocative character-and-place seamless loop that balances lonely intimacy with alien coastal vastness.
Constraints: strictly instrumental, no vocals, no heavy percussion, no melodramatic soap-opera strings.
```

### 3.3 `bgm_a3_salvamento_sera` — Los Cazadores y la Mujer que Cae del Puente
- **Archivo:** `game/audio/bgm/bgm_a3_salvamento_sera.ogg`
- **Escenografía:** Emboscada de los cazadores en el puente, la red en el barrio de las tinajas y el salto de Sera con espada y magia de viento (`a3_e2_2`, `a3_e2_3`, `a3_e3_1`, `a3_e3_2`).
- **Ficha:** 142 BPM · Fa# menor · 2:20 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Espada y Viento.
- **Intención dramática:** Acero limpio, magia de viento que corta el aire como agua densa y una caída letal desde seis metros. Elegante, veloz, cortante y mortal.

```text
Create a razor-sharp, agile dark-fantasy sword-and-wind-magic battle BGM depicting an ambush by bounty hunters and a lethal swordswoman leaping off a stone bridge to intervene.
Tempo: brisk, cutting 142 BPM in F# minor.
Instrumentation: virtuosic driving solo violin and agile chamber strings playing slashing staccato figures and rapid minor arpeggios; crisp dry percussion (tight frame drums, wood rims, metallic steel-like accents); breathy high wooden flute and windswept cymbal swells evoking slashing wind magic; anchored by punchy cello ostinatos.
Mood & texture: swift, deadly, surgical, graceful yet merciless—not heroic anime triumph, but lethal precision in narrow ash-stained alleys.
Structure: kinetic, seamless combat loop with sharp dynamic turns like sword parries and wind gusts.
Constraints: strictly instrumental, no vocals, no rock electric guitars, no cheesy upbeat synth leads, no grandiose brass fanfare.
```

### 3.4 `bgm_a3_cueva_pasado_sera` — La Cueva de Cobre y el Pasado de Sera
- **Archivo:** `game/audio/bgm/bgm_a3_cueva_pasado_sera.ogg`
- **Escenografía:** Campamento en la cueva con fuego azul de maná, el relato de la casa de ventanas tapiadas, el síndrome y la confesión o mentira (`a3_e4_1`, `a3_e4_2`, `a3_e4_3`, `a3_e4_4`).
- **Ficha:** 56 BPM · Re menor · 2:40 min · Loop: Sí · Intensidad: 1/5 · Leitmotivs: Espada y Viento + Trámite.
- **Intención dramática:** La escena más íntima y dolorosa de la primera mitad. Dos personas rotas alrededor de un fuego azul que alumbra sin calentar; ternura enferma, trauma y confesión fría como un acta.

```text
Create a fragile, heartbreakingly intimate nocturnal chamber BGM set inside a copper-scented cave lit only by a cold blue mana fire during a quiet, devastating confession.
Tempo: very slow 56 BPM in D minor.
Instrumentation: an ultra-intimate close-mic felt piano (hearing the soft mechanical hammers) playing sparse, delicate minor chords with long silences; a tender, aching solo cello and hushed solo viola trading broken unfinished phrases; and a faint luminous low glass-like shimmer evoking cold blue firelight that illuminates without warming.
Mood & texture: raw vulnerability, quiet trauma, damaged tenderness, cold comfort, two hollow souls finding terrifying recognition in each other.
Structure: gentle, sparse, deeply emotional seamless loop that never swells into loud climax—staying whispered and close.
Constraints: strictly instrumental, no vocals, no percussion, no sweet romantic clichés, no lush orchestral swells.
```

### 3.5 `bgm_a3_carretera_ceniza_tierras` — Carretera de Ceniza, Aldea Migurd, Kurasuma y Bosque Petrificado
- **Archivo:** `game/audio/bgm/bgm_a3_carretera_ceniza_tierras.ogg`
- **Escenografía:** Colinas de escoria, aldea Migurd, el pozo de maná del Ojo Viejo, ciudad de conchas de Kurasuma y el Bosque Petrificado (`a3_e5_1`, `a3_e5_2`, `a3_e5_3`, `a3_e5_4`).
- **Ficha:** 78 BPM · Mi frigio dominante / exótico oscuro · 2:40 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Cráter y Hambre.
- **Intención dramática:** Un continente honesto, árido, antiguo y extraño donde el maná se oye en el silencio. Instrumentos de viento étnicos, piedra, hueso y una atmósfera alienígena fascinante.

```text
Create an atmospheric, alien dark-fantasy travel BGM for crossing an arid volcanic Demon Continent of ash roads, stone-tree petrified forests, and strange non-human settlements.
Tempo: steady nomadic 78 BPM in E Phrygian Dominant with microtonal coloration.
Instrumentation: a haunting, dusty Armenian duduk or breathy dark ney flute playing ancient, non-Western modal phrases; dry stone-and-bone percussion and muted bendir frame drum; plucked acoustic oud/saz with dark metallic resonance; and shimmering low spectral mana drones (bowed metal and deep cello fifths).
Mood & texture: arid, ancient, harsh yet strangely honest, vast volcanic wilderness filled with dense mana, alien civilization with its own dignity and danger.
Structure: hypnotic desert-ash traversal seamless loop with shifting wind and percussion textures.
Constraints: strictly instrumental, no vocals, no generic sci-fi synths, no cheerful adventure rhythm.
```

### 3.6 `bgm_a3_primer_banquete_ojos` — El Primer Banquete y los Ojos Demoníacos
- **Archivo:** `game/audio/bgm/bgm_a3_primer_banquete_ojos.ogg`
- **Escenografía:** Trampa en Gaslow, el corazón que late, el ritual de Devorar, la transformación corporal y el despertar mirando el resplandor rojo de Rikarisu (`a3_e6_1`–`a3_e6_4`, `a3_e7_1`–`a3_e7_5`).
- **Ficha:** 64 BPM · Si menor / Locrio · 2:30 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Cráter y Hambre.
- **Intención dramática:** Asco, extrañeza ritual y la adicción oscura del poder prohibido. Sangre con sabor a cobre, pupilas verticales y el cuerpo dejando atrás definitivamente a Eberardo.

```text
Create a dark, hypnotic forbidden-ritual BGM depicting a grotesque demonic blood-and-heart devouring rite and physical transformation into a demon.
Tempo: heavy ritualistic 64 BPM in B Locrian / minor.
Instrumentation: deep pulsing tribal bass drums mimicking a massive pounding heart, guttural low bowed contrabasses and distorted cello overtones, eerie whispered wind-like wordless low male throat-drone texture, resonant bronze bowls and bone rattles, and a creeping dark harmonic swell as supernatural vision awakens.
Mood & texture: visceral revulsion mixed with intoxicating dark power, metallic taste of copper and blood, occult transformation, ancient hunger awakening in the veins.
Structure: slow, suffocating ritual build that locks into a hypnotic, ominous seamless loop.
Constraints: strictly instrumental (any vocal texture strictly non-lyrical, low atmospheric throat drone only), no rock guitars, no horror jump scares.
```

---

## Arco 4 — Logro ser el Señor Demonio (`4-logro-ser-el-senor-demonio.md`)

### 4.1 `bgm_a4_llanuras_gaslow_duelos` — Llanuras de Gaslow y Duelos Tribales
- **Archivo:** `game/audio/bgm/bgm_a4_llanuras_gaslow_duelos.ogg`
- **Escenografía:** Llanuras de azufre frío, campamento Arralla de tipis cosidos con maná, duelo contra Vek, banquete del corazón y la escalada de las dieciséis tribus (`a4_e1_1`–`a4_e1_6`).
- **Ficha:** 116 BPM · Do# menor / Frigio (compás irregular 7/8 o 5/4) · 2:20 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Cráter y Hambre.
- **Intención dramática:** La ley del más fuerte entre colinas de basalto. Percusión tribal asimétrica, cuernos de guerra roncos y brutalidad disciplinada.

```text
Create a fierce, predatory tribal demon-warfare BGM set across sulfur plains and basalt-hill encampments during ritual duels for dominance.
Tempo: relentless 116 BPM in an asymmetrical 7/8 time signature, C# Phrygian.
Instrumentation: pounding layered hide drums, heavy deep war toms, dry bone-clack percussion, raw brassy animal war horns (shofar/bukkehorn style) blasting guttural low fifths, aggressive sawing low cellos and bowed lyra/morin khuur playing fierce jagged phrases.
Mood & texture: ruthless, volcanic, territorial, blood-and-ash meritocracy, brutal primal strength with cold predatory focus.
Structure: driving, trance-like irregular rhythmic seamless loop with savage percussion accents.
Constraints: strictly instrumental, no vocals, no modern metal guitars, no Hollywood heroic brass fanfares.
```

### 4.2 `bgm_a4_crater_rikarisu` — El Cráter de Rikarisu y la Burocracia Antigua
- **Archivo:** `game/audio/bgm/bgm_a4_crater_rikarisu.ogg`
- **Escenografía:** La carretera cicatriz de ceniza, descenso en espiral por la pared interior del cráter de Rikarisu y la petición de audiencia ante escribanos demoníacos (`a4_e2_1`, `a4_e2_2`, `a4_e2_3`).
- **Ficha:** 60 BPM · Re menor / Frigio · 2:40 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Cráter y Hambre + Trámite.
- **Intención dramática:** Arquitectura monumental tallada dentro de una boca de obsidiana y una burocracia milenaria aún más opresiva que la humana. Grandeza ciclópea y asfixiante.

```text
Create a monumental, oppressive dark-fantasy city BGM depicting Rikarisu, a colossal obsidian demon citadel built inside a deep volcanic crater with ancient bureaucracy.
Tempo: colossal slow 60 BPM in D Phrygian.
Instrumentation: massive cavernous cathedral pipe organ sustaining deep subterranean pedal chords, solemn low brass (contrabass trombones and dark French horns) moving in slow ancient blocks, echoing bronze temple bells, dry stony ticking percussion like ancient abacuses and carved seals, and vast subterranean chamber reverb.
Mood & texture: cyclopean scale, ancient stone and ash, heavy majesty, cold imperial gravity mixed with eerie Lovecraftian antiquity.
Structure: grand, slow-breathing architectural seamless loop that commands awe without heroics.
Constraints: strictly instrumental, no vocals, no fast battle drums, no cheesy gothic rock organ solos.
```

### 4.3 `bgm_a4_corte_de_vorgath` — El Salón sin Techo y el Banquete de la Luna Verde
- **Archivo:** `game/audio/bgm/bgm_a4_corte_de_vorgath.ogg`
- **Escenografía:** Salón del trono sin techo excavado en roca, conversaciones venenosas con Vorgath, las tres facciones de la corte y el banquete anual de la luna verde (`a4_e3_1`–`a4_e3_3`, `a4_e4_1`–`a4_e4_3`).
- **Ficha:** 84 BPM · Sol menor (3/4, vals sombrío) · 2:40 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Cráter y Hambre + Trámite.
- **Intención dramática:** La cortesía letal de un anfitrión gigante que puede devorarte mientras sonríe. Lujo decadente, veneno en la copa y vals aristocrático podrido bajo un cielo verde.

```text
Create a decadent, venomous dark-aristocratic court BGM set in an open-sky obsidian throne room during an eerie green-moon demon banquet.
Tempo: stately, sinister 84 BPM in 3/4 dark waltz time, G minor with chromatic twists.
Instrumentation: an ornate dark harpsichord playing intricate, slightly poisoned arpeggios; a refined chamber string quartet (violins, viola, cello) gliding through elegant yet unsettling minor melodies with subtle detuned slides; deep velvet French horns and bassoon echoing aristocratic menace; and subtle crystal goblet-like high harmonics.
Mood & texture: polite cruelty, gilded decadence over bone and ash, courtly intrigue, smiling monsters exchanging fatal secrets over wine.
Structure: hypnotic, sophisticated dark court waltz seamless loop suitable for tense political dialogue.
Constraints: strictly instrumental, no vocals, no cartoon Halloween spookiness, no heavy battle percussion.
```

### 4.4 `bgm_a4_la_punalada_transposicion` — La Puñalada y la Transposición de Alma
- **Archivo:** `game/audio/bgm/bgm_a4_la_punalada_transposicion.ogg`
- **Escenografía:** La noche en que Vorgath baja la guardia, el golpe de Sera que no basta, y el ritual lovecraftiano de la Transposición donde dos almas luchan por el mismo cuerpo gigante (`a4_e5_1`, `a4_e5_2`, `a4_e6_1`–`a4_e6_3`).
- **Ficha:** 92 BPM → tensión creciente · Do# locrio / disonante · 2:30 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Cráter y Hambre + Espada y Viento + Trámite.
- **Intención dramática:** Traición absoluta y horror cósmico corporal. Un doble latido cardíaco desfasado (dos almas disputándose el cuerpo de Vorgath) que estalla en disonancia abismal y renace en terror majestuoso.

```text
Create an overwhelming, terrifying dark-fantasy climax BGM depicting a desperate assassination attempt followed by a forbidden Lovecraftian soul-transposition ritual between two minds fighting for one colossal demon body.
Tempo: urgent, staggering 92 BPM with shifting polyrhythmic tension, C# Locrian / dissonant orchestral minor.
Instrumentation: seismic bass drums beating an unsteady double-heartbeat pulse; screaming dissonant string clusters and violent cello tremolos; mammoth pipe organ chords clashing against guttural low brass blasts; eerie metallic screeches and deep wordless dissonant low choir swells; building into terrifying dark majesty.
Mood & texture: betrayal, psychic horror, cosmic dread, flesh and soul tearing apart, frantic lethal struggle transforming into monstrous ascension.
Structure: relentless high-drama escalation designed as an intense climax seamless loop.
Constraints: strictly instrumental (wordless dark choir pad texture only, no lyrics), no electric guitars, no generic sci-fi bass drops.
```

### 4.5 `bgm_a4_amantes_de_ceniza` — La Mañana del Trono y la Señora de la Maldad
- **Archivo:** `game/audio/bgm/bgm_a4_amantes_de_ceniza.ogg`
- **Escenografía:** Amanecer color huevo batido sobre el salón destrozado de Rikarisu, Kazuki en el cuerpo de Vorgath y Sera coronada junto a él (`a4_e7_1`, `a4_e7_2`, `a4_e7_3`).
- **Ficha:** 60 BPM · Re menor · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Cráter + Espada y Viento + Trámite.
- **Intención dramática:** Coronación entre escombros y silencio. No es triunfo glorioso: es el pacto definitivo de dos monstruos que solo se tienen el uno al otro sobre un trono de basalto.

```text
Create a somber, darkly regal coronation BGM set at a sickly pale dawn inside a shattered obsidian throne room, as two broken villains claim an empire of ash together.
Tempo: slow, stately 60 BPM in D minor.
Instrumentation: a rich, solemn solo cello intertwining with a fragile solo viola (merging two character motifs), supported by majestic yet hollow pipe organ chords, warm dark French horns playing restrained noble intervals tinged with grief, and distant soft timpani rolls.
Mood & texture: cold grandeur, ash-stained intimacy, ruined splendor, dark romance stripped of innocence, heavy crown on tired shoulders.
Structure: dignified, slowly blooming tragic imperial seamless loop.
Constraints: strictly instrumental, no vocals, no bright major triumph, no triumphant wedding or heroic fanfare.
```

---

## Arco 5 — Guerra contra los humanos (`5-guerra-contra-los-humanos.md`)

### 5.1 `bgm_a5_consejo_contabilidad` — La Garganta del Trono y la Contabilidad de la Guerra
- **Archivo:** `game/audio/bgm/bgm_a5_consejo_contabilidad.ogg`
- **Escenografía:** Mesa larga de obsidiana agrietada, consejo de generales demoníacos, escritorio solitario con lámpara de maná y el mapa de invierno del punto de quiebre (`a5_e1_1`, `a5_e1_2`, `a5_e1_3`, `a5_e7_1`).
- **Ficha:** 82 BPM · La menor · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Trámite + Cráter.
- **Intención dramática:** La guerra tratada como planilla contable: raciones, esclavos, kilómetros, bajas. Frío, metódico, obsesivo y siniestro (eco de *Overlord* + *Romelia Senki*).

```text
Create a cold, calculating dark war-room strategy BGM depicting a demon overlord and his generals planning a continental invasion like a ruthless accounting spreadsheet over an obsidian map table.
Tempo: precise, mechanical 82 BPM in A minor.
Instrumentation: crisp tight pizzicato cellos and violas ticking like an unforgiving ledger; a dry contrabassoon and low clarinets weaving a sinister analytical motif; subterranean dripping-water-like muted marimba or wood percussion; and a dark low organ/string bed humming like underground water beneath the crater.
Mood & texture: clinical malice, imperial logistics, cold intellect, methodical conquest without passion or rage, chess played with human lives.
Structure: steady, hypnotic tactical seamless loop built for council debates and strategic decision screens.
Constraints: strictly instrumental, no vocals, no explosive war drums, no emotional melody.
```

### 5.2 `bgm_a5_primera_aldea_ocupacion` — La Primera Aldea: Ultimátum, Balanza y Horcas
- **Archivo:** `game/audio/bgm/bgm_a5_primera_aldea_ocupacion.ogg`
- **Escenografía:** Camino polvoriento, plaza de la aldea frente a la iglesia, mesa con balanza de esclavos, círculo de fuego verde o seis horcas bajo sol blanco (`a5_e2_1`–`a5_e2_5`).
- **Ficha:** 54 BPM · Mi menor / Frigio · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Campana Rota + Trámite.
- **Intención dramática:** Terror administrativo bajo luz blanca sin piedad. Ocupación sistemática de una aldea indefensa donde la crueldad se administra con recibos y balanzas.

```text
Create a bleak, chilling occupation-and-atrocities dark ambient chamber cue set in a conquered medieval village square under harsh white noon light.
Tempo: dreadfully slow 54 BPM in E Phrygian.
Instrumentation: a cracked distant village church bell ringing hollowly; frozen high violin drones stretched thin like merciless white sunlight; slow, heavy dragging contrabass notes; faint scraping metallic chains and dry wooden creaks; and sparse mournful solo cello sighs that die quickly.
Mood & texture: pitiless daylight terror, cold subjugation, administrative cruelty, dust, fear, and broken rural silence.
Structure: austere, suffocating seamless loop with heavy negative space.
Constraints: strictly instrumental, no vocals, no action drums, no sentimental weeping strings.
```

### 5.3 `bgm_a5_millishion_coalicion` — Millishion, Sala de los Vitrales y la Coalición del Sur
- **Archivo:** `game/audio/bgm/bgm_a5_millishion_coalicion.ogg`
- **Escenografía:** Catedral y sala de los vitrales en la capital del Reino Santo de Milis, el general Varga, la Iglesia y la cruzada desesperada de los pobres (`a5_e3_1`, `a5_e3_2`, `a5_e3_3`).
- **Ficha:** 74 BPM · Do menor · 2:30 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Campana Rota + Luz que Cuesta.
- **Intención dramática:** Fe institucional, vitrales solemnes, hipocresía noble y el cansancio honrado de soldados viejos como el general Varga preparándose para una cruzada imposible.

```text
Create a grave, ecclesiastical dark-fantasy political BGM set in a grand stained-glass cathedral council hall as a terrified human holy empire forms a desperate war coalition.
Tempo: stately marching 74 BPM in C minor.
Instrumentation: resonant cathedral pipe organ playing severe liturgical minor chords; solemn muted trumpets and dark French horns evoking exhausted military nobility; a distant dry military snare drum tapping a restrained funeral-march cadence; low church cellos and a hushed, distant wordless liturgical male choir pad reverberating under stone vaults.
Mood & texture: austere piety, political hypocrisy mixed with genuine mortal dread, heavy armor and stained glass, grim crusade born of desperation rather than glory.
Structure: solemn, dignified seamless loop balancing church grandeur with underlying decay.
Constraints: strictly instrumental (only faint wordless liturgical choir drone if used, no lyrics), no triumphant bright fanfare.
```

### 5.4 `bgm_a5_romelia_logistica` — El Barco de la Condesa Romelia y el Libro de las Dos
- **Archivo:** `game/audio/bgm/bgm_a5_romelia_logistica.ogg`
- **Escenografía:** El barco y la libreta de la Condesa Romelia, la taberna fronteriza neutral y el espejo narrativo entre el libro de Romelia y el de Sera (`a5_e4_1`, `a5_e4_2`, `a5_e4_3`).
- **Ficha:** 90 BPM · Sol menor / Dórico · 2:25 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite + Luz que Cuesta.
- **Intención dramática:** Resistencia basada en tinta, trigo, mapas y noches sin dormir. Elegancia cansada, tenacidad intelectual y duelo silencioso de espionaje entre dos mujeres brillantes.

```text
Create a taut, intelligent chamber espionage-and-logistics BGM representing a tireless exiled countess organizing human resistance through ledgers, supply routes, and coded letters.
Tempo: briskly focused, tireless 90 BPM in G Dorian.
Instrumentation: an insistent, crisp acoustic harpsichord or muted chamber piano driving a steady pulse like a quill racing across paper; an expressive, resolute yet weary solo cello carrying a sharp baroque-inspired minor melody; agile supporting viola and double bass; and subtle dry brushed percussion.
Mood & texture: sleep-deprived brilliance, ink-stained fingers, candlelit maps, dignified grit, quiet intellectual duel against an overwhelming dark empire.
Structure: intricate, propulsive chamber seamless loop that stays tight and cerebral under dialogue.
Constraints: strictly instrumental, no vocals, no modern spy jazz or electronic synths, no bombastic war horns.
```

### 5.5 `bgm_a5_batalla_brumalbajo` — La Batalla del Valle de Brumalbajo (Las Once Horas)
- **Archivo:** `game/audio/bgm/bgm_a5_batalla_brumalbajo.ogg`
- **Escenografía:** Regreso al valle de Brumalbajo en niebla, once horas de carnicería, barro, picas y agotamiento hasta el repliegue nocturno (`a5_e5_1`, `a5_e5_2`, `a5_e5_3`).
- **Ficha:** 112 BPM · Re menor · 2:40 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Cráter + Luz que Cuesta.
- **Intención dramática:** Guerra anti-heroica y agotadora. Sin solos gloriosos: barro, acero mojado, cajas militares sucias, metales abrasivos y la maquinaria interminable de once horas matando.

```text
Create a brutal, exhausting, anti-heroic medieval war battle BGM depicting an eleven-hour mud-and-fog slaughter in a valley with no heroes, only grinding attrition.
Tempo: heavy, relentless 112 BPM in D minor.
Instrumentation: thunderous muddy war drums, heavy field snares and deep orchestral bass drums driving an unyielding iron march; abrasive low brass (trombones, cimbasso, French horns) blaring stark tragic war chords; churning dark cellos and violins surging like waves of infantry; and harsh metallic anvil/shield-like rhythmic strikes.
Mood & texture: mud, cold fog, iron exhaustion, grinding meat-grinder warfare, grim tragedy and raw weight rather than glorious adventure.
Structure: heavy, surging relentless battle seamless loop that feels physically exhausting and inescapable.
Constraints: strictly instrumental, no vocals, no triumphant soaring major horns, no rock drums or guitars.
```

### 5.6 `bgm_a5_fortaleza_piedra_nieve` — El Asedio Nocturno de Piedra Nieve
- **Archivo:** `game/audio/bgm/bgm_a5_fortaleza_piedra_nieve.ogg`
- **Escenografía:** La fortaleza invernal que cierra el paso del norte, el asalto nocturno con tres mil muertos por bando y el pacto de sangre (`a5_e6_1`, `a5_e6_2`).
- **Ficha:** 124 BPM · Fa menor · 2:30 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Cráter + Espada y Viento.
- **Intención dramática:** Nieve manchada de negro, muros rompiéndose en la oscuridad, viento glacial y desesperación feroz de ambos bandos.

```text
Create a ferocious, freezing nocturnal siege battle BGM set during a blood-soaked winter assault on a northern mountain fortress.
Tempo: fierce, driving 124 BPM in F minor.
Instrumentation: howling icy wind textures woven into slashing frantic orchestral strings; monumental siege battering-ram drums and rapid war taikos; searing tragic brass chords tearing through darkness; dark low pipe organ reinforcement; and haunting distant wordless low choir shouts of doom.
Mood & texture: freezing night, falling snow and firelight, desperate last stand, brutal winter carnage, overwhelming momentum and cold dread.
Structure: high-stakes dark siege seamless loop maintaining razor-sharp nocturnal urgency.
Constraints: strictly instrumental (only dark atmospheric wordless choir texture if used, no lyrics), no uplifting heroic resolution.
```

---

## Arco 6 — Overlord (Final Canónico Oscuro) (`6-overlord.md`)

### 6.1 `bgm_a6_palacio_asura_corona` — Palacio de Asura y Cancillería de la Ceniza
- **Archivo:** `game/audio/bgm/bgm_a6_palacio_asura_corona.ogg`
- **Escenografía:** Salón del trono de Asura con vidrieras rotas por flechas, el discurso que no hay, la Cancillería convertida en una oficina de Shinjuku, distritos con marca de sangre e informes de Sera (`a6_e1_1`, `a6_e1_2`, `a6_e2_1`–`a6_e2_3`).
- **Ficha:** 68 BPM · Re menor · 2:40 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Trámite + Cráter.
- **Intención dramática:** La corona conseguida es solo otro trámite infinito. Un himno imperial majestuoso que se ha enfriado hasta convertirse en burocracia helada y rutina de oficina eterna.

```text
Create a hollow, monumentally cold imperial BGM depicting a conquered human palace turned into an eternal bureaucratic empire of ash and blood-marked subjects.
Tempo: rigid, unfeeling 68 BPM in D minor.
Instrumentation: grand echoing cathedral pipe organ playing a slow, austere imperial progression stripped of joy; a cold mechanical felt piano ticking a subtle bureaucratic counter-rhythm (callback to modern office monotony); vast detached chamber strings holding icy chords; and distant muted brass echoing down empty marble corridors.
Mood & texture: victorious yet dead inside, shattered stained glass, endless folders and decrees, sterile imperial permanence, cold administrative tyranny.
Structure: stately, motionless seamless loop that evokes an empire running smoothly like a soulless machine.
Constraints: strictly instrumental, no vocals, no bombastic villain laughter energy, no warm emotional resolution.
```

### 6.2 `bgm_a6_resistencia_y_sombra` — El Archivo de la Resistencia y la Carta del Barco
- **Archivo:** `game/audio/bgm/bgm_a6_resistencia_y_sombra.ogg`
- **Escenografía:** Informes de la resistencia, el encuentro con la prisionera sobreviviente (la sombra) y la lectura de la carta de Romelia desde el exilio (`a6_e3_1`, `a6_e3_2`, `a6_e3_3`).
- **Ficha:** 64 BPM · Si menor · 2:25 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite + Luz que Cuesta.
- **Intención dramática:** El eco humano que se resiste a morir aunque haya perdido la guerra. Tensión psicológica sobria, dignidad cansada frente a un tirano inmortal.

```text
Create a quiet, tense nocturnal chamber cue for a dark imperial interrogation and reading a defiant letter from an exiled resistance leader.
Tempo: measured 64 BPM in B minor.
Instrumentation: a lonely muted solo viola carrying a restrained, dignified melodic line; dark dry piano chords spaced wide apart; a deep bowed contrabass pedal humming like dungeon stone; and faint ticking shadows on muted harpsichord strings.
Mood & texture: quiet defiance under crushing power, lamp-lit shadows, ink on paper, psychological stillness, memory refusing to be erased.
Structure: intimate, restrained seamless loop built for sharp verbal confrontation.
Constraints: strictly instrumental, no vocals, no percussion, no dramatic action swells.
```

### 6.3 `bgm_a6_eternidad_y_notas` — La Eternidad, el Destello de Eberardo y Siglos Después
- **Archivo:** `game/audio/bgm/bgm_a6_eternidad_y_notas.ogg`
- **Escenografía:** El cuerpo que no envejece, noche de tormenta cincuenta años después con el último destello de Eberardo, última noche de Sera a los ochenta y siete años, el escritorio siglos después y el regreso a las notas (`a6_e4_1`–`a6_e4_3`, `a6_e5_1`–`a6_e5_3`).
- **Ficha:** 50 BPM · Re menor / La menor · 3:00 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite + Campana Rota + Espada y Viento.
- **Intención dramática:** El cierre más desolador de la obra. El tiempo devora a todos menos al monstruo en el trono; Sera envejece y muere, Eberardo parpadea una última vez y el motivo del Arco 0 regresa en la eternidad vacía.

```text
Create a devastatingly lonely, cosmic minimalist requiem BGM depicting centuries passing for an immortal demon overlord as his only lover grows old and dies, leaving him alone at a desk writing endless notes forever.
Tempo: glacially slow 50 BPM in D minor drifting into empty A minor.
Instrumentation: an ultra-sparse solo felt piano with vast timeless hall reverb playing a fading, hypnotic two-note motif (echoing the very first detention-cell theme); a deeply grieving solo cello slowly dissolving into thin air; one single distant ghostly church bell ringing far in the past; and a vast cold ambient string haze like endless centuries of ash.
Mood & texture: infinite solitude, entropy, hollow immortality, aching loss without redemption, a filing cabinet at the end of time.
Structure: slow, hauntingly sparse meditative seamless loop that fades gently toward emptiness and cycles seamlessly.
Constraints: strictly instrumental, no vocals, no percussion, no sentimental soaring climax—keep it stripped, vast, and quietly crushing.
```

---

## Arco 6b — Héroe de otro mundo da la victoria (`6b-heroe-victoria.md`)

### 6b.1 `bgm_a6b_convocacion_catedral` — La Convocación en la Catedral de Millishion
- **Archivo:** `game/audio/bgm/bgm_a6b_convocacion_catedral.ogg`
- **Escenografía:** Plaza de la Catedral bajo lluvia menuda, el primer círculo con seis hombres atados, el segundo círculo de magia prohibida del tiempo y la aparición del joven Ren Kagami (`a6b_e1_1`–`a6b_e1_4`).
- **Ficha:** 72 BPM · Mi menor / Lidio oscuro · 2:30 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Campana Rota + Luz que Cuesta.
- **Intención dramática:** Un milagro que huele a ozono, papel quemado y sacrificio humano. Grandeza sacra inquietante donde la salvación nace manchada de culpa.

```text
Create an awe-inspiring yet deeply unsettling dark sacred-ritual BGM depicting a desperate cathedral summoning ceremony under fine rain that sacrifices human lives to pull a teenage hero from another world.
Tempo: solemn 72 BPM in E minor with eerie Lydian harmonic flashes.
Instrumentation: thunderous cathedral pipe organ and tolling rain-dampened church bells; an ethereal, haunting wordless choir suspended in vast stone acoustics; shimmering crystalline glass-harmonica and celesta arpeggios evoking forbidden time magic and ozone; grounded by deep ominous timpani rolls and tense low strings.
Mood & texture: terrifying sanctity, blinding unnatural light, ozone and incense, desperate salvation bought at a monstrous moral cost.
Structure: ceremonial, steadily building supernatural swell looping seamlessly in heightened ritual suspense.
Constraints: strictly instrumental (wordless sacred choir texture only, no lyrics), no cheerful fantasy RPG sparkle, no pop drums.
```

### 6b.2 `bgm_a6b_cuartel_y_sabia` — El Cuartel, el Estudio de Veyra y el Espejo de Rikarisu
- **Archivo:** `game/audio/bgm/bgm_a6b_cuartel_y_sabia.ogg`
- **Escenografía:** Cuartel de la Coalición, sala del mapa lleno de alfileres rojos, el estudio de la sabia Veyra y el espejo de agua negra que muestra Rikarisu (`a6b_e2_1`–`a6b_e2_4`).
- **Ficha:** 76 BPM · La menor / Dórico · 2:30 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Luz que Cuesta + Cráter.
- **Intención dramática:** El peso insoportable sobre los hombros de un chico de diecisiete años rodeado de mapas perdidos, libros prohibidos y la visión del monstruo al que debe matar.

```text
Create a pensive, heavy-hearted dark-fantasy preparation BGM set in a candlelit coalition barracks, a cluttered sage's arcane study, and before a black-water scrying mirror.
Tempo: thoughtful 76 BPM in A Dorian.
Instrumentation: warm yet tired Celtic harp and delicate celesta playing inquisitive arcane patterns; a noble but burdened solo cello and soft French horn hinting at reluctant heroism; low shadowy string sustains; and subtle mysterious water-like glass harmonics when gazing into dark magic.
Mood & texture: quiet determination tinged with fear, ancient books and dust, the crushing weight placed on a seventeen-year-old's shoulders, mystery shadowed by impending war.
Structure: restrained, evocative chamber-fantasy seamless loop ideal for council briefings and arcane exposition.
Constraints: strictly instrumental, no vocals, no bright upbeat JRPG town cheerfulness, no loud percussion.
```

### 6b.3 `bgm_a6b_campana_tarem_desfiladero` — La Campaña: Romelia, Tarem, el Desfiladero y la Mina
- **Archivo:** `game/audio/bgm/bgm_a6b_campana_tarem_desfiladero.ogg`
- **Escenografía:** Campamento logístico de Romelia, la aldea quemada de Tarem con ceniza blanca, la emboscada en el desfiladero de la Espada Santa y el rescate en la mina del cráter (`a6b_e3_1`–`a6b_e3_4`).
- **Ficha:** 104 BPM · Sol menor · 2:35 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Luz que Cuesta.
- **Intención dramática:** Campaña militar dura, valiente pero sangrienta. Determinación humana que avanza entre aldeas quemadas y minas de esclavos sin olvidar el horror que ve.

```text
Create a resolute, bittersweet dark-fantasy campaign march BGM depicting a battered human liberation army fighting through ash-burned villages, rocky ambushes, and slave mines toward a demon crater.
Tempo: steady, determined 104 BPM in G minor.
Instrumentation: crisp driving field snares and deep marching war drums; noble yet scarred French horns and low brass carrying a grim heroic melody that resolves bitterly; urgent rhythmic strings (cellos and violas) pushing forward; and a poignant solo violin counter-line grieving the burned villages along the road.
Mood & texture: exhausted courage, muddy boots and ash, grit and sacrifice, hard-won hope that never forgets its dead.
Structure: forward-moving campaign seamless loop balancing martial determination with tragic undercurrent.
Constraints: strictly instrumental, no vocals, no glossy triumphant Hollywood brass, no synthetic rock beats.
```

### 6b.4 `bgm_a6b_asalto_trono_final` — La Caída de Rikarisu y el Combate Final en el Trono
- **Archivo:** `game/audio/bgm/bgm_a6b_asalto_trono_final.ogg`
- **Escenografía:** Infiltración en el castillo, la cripta del altar de la transposición con Veyra, y el duelo final de vida o muerte en el salón del trono entre Ren, Sera y Kazuki/Vorgath (`a6b_e4_1`–`a6b_e4_6`).
- **Ficha:** 146 BPM · Re menor · 2:50 min · Loop: Sí · Intensidad: 5/5 · Leitmotivs: Luz que Cuesta + Cráter + Espada y Viento.
- **Intención dramática:** El choque definitivo de toda la ruta heroica: la magia del tiempo y la esperanza mortal contra el cuerpo monstruoso de Vorgath lleno de bocas y corazones devorados. Épico, oscuro, desesperado y trágico.

```text
Create a breathtaking, tragic dark-fantasy final boss battle BGM depicting a desperate showdown inside an obsidian throne room between an otherworldly time-magic hero and a monstrous demon overlord.
Tempo: fierce, soaring 146 BPM in D minor.
Instrumentation: full dark symphonic orchestra—ferocious high-speed violin and cello ostinatos, thunderous timpani and mammoth war taikos, massive cathedral pipe organ clashing with blazing tragic French horns and trumpets, shimmering rapid celesta/harp time-magic arpeggios cutting through monstrous low brass, and a dramatic dark wordless orchestral choir soaring at the apex.
Mood & texture: apocalyptic clash, desperate courage against abysmal horror, devastating emotional stakes, tragic grandeur rather than clean anime victory.
Structure: multi-layered climactic battle seamless loop with a dramatic high-tension bridge before exploding back into the main motif.
Constraints: strictly instrumental (dramatic wordless orchestral choir only, no lyrics), no electric guitar metal clichés, no bright cheerful major key victory fanfare.
```

### 6b.5 `bgm_a6b_luz_que_cuesta` — La Luz que Cuesta: Tarem, el Campo de Lápidas y la Puerta
- **Archivo:** `game/audio/bgm/bgm_a6b_luz_que_cuesta.ogg`
- **Escenografía:** Tarem reconstruida a medias seis meses después, el campo de cientos de lápidas al atardecer, la puerta de regreso de Ren en Millishion y el plano final de luz ordinaria (`a6b_e5_1`–`a6b_e5_4`).
- **Ficha:** 66 BPM · Sol mayor / Mi menor (agridulce) · 2:50 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Luz que Cuesta.
- **Intención dramática:** Una luz normal de tarde —ni dorada ni roja— que no olvida a los muertos. Paz humilde, reconstrucción lenta, duelo y despedida.

```text
Create a deeply moving, bittersweet dark-fantasy epilogue BGM depicting a half-rebuilt village, a hillside field of hundreds of wooden gravestones at dusk, and a tired young hero standing before the portal home.
Tempo: gentle, breathing 66 BPM transitioning softly between E minor and warm bittersweet G major.
Instrumentation: intimate warm acoustic fingerpicked guitar and soft felt piano carrying a tender, scarred melody; a lyrical solo cello and warm chamber strings rising gently with quiet grief and healing; a faint single bronze village bell ringing peacefully in the distance; and soft breathy wooden flute harmonics.
Mood & texture: ordinary afternoon light after catastrophe, soil mixed with ash, remembrance, dignified sorrow, fragile earned peace without cheap triumph.
Structure: tender, slowly blossoming epilogue seamless loop that breathes naturally and leaves a lingering ache.
Constraints: strictly instrumental, no vocals, no percussion, no overly sweet Disney-style orchestral fanfare.
```

---

## Arco 6c — Héroe muere, protagonista muere, la amiga firma la paz (`6c-heroe-muerte-paz.md`)

### 6c.1 `bgm_a6c_paso_del_lamento` — El Paso del Lamento y la Muerte del Héroe
- **Archivo:** `game/audio/bgm/bgm_a6c_paso_del_lamento.ogg`
- **Escenografía:** Campamento humano bajo lluvia menuda, la corte de Rikarisu, la trampa en la curva de la Lágrima, la tienda con el cadáver de Ren y la pluma blanca entregada a Kazuki (`a6c_e1_1`–`a6c_e1_5`).
- **Ficha:** 62 BPM · Do menor · 2:40 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Luz que Cuesta + Cráter.
- **Intención dramática:** La esperanza se rompe en el barro de un desfiladero estrecho. Marcha fúnebre militar bajo lluvia, trompa solitaria llorando y el silencio helado tras la muerte del héroe.

```text
Create a shattering, rain-soaked military tragedy BGM depicting a narrow rocky gorge ambush where the human hero falls in the mud, leaving an army broken in silence.
Tempo: heavy funeral march 62 BPM in C minor.
Instrumentation: slow, muffled rain-dampened military bass drum and distant muffled snare; a solitary grieving French horn crying a broken noble motif over dark heavy low strings (cellos and contrabasses); subtle soft falling-rain texture blended into bowed cymbals; and stark hollow organ pauses.
Mood & texture: hopeless rain, mud and narrow dark rock walls, extinguished hope, numb disbelief, the unbearable quiet of an empty tent after defeat.
Structure: solemn, crushing tragic seamless loop that swells in quiet grief before sinking into hollow stillness.
Constraints: strictly instrumental, no vocals, no fast action tempo, no heroic comeback swell.
```

### 6c.2 `bgm_a6c_tienda_punalada` — La Tienda del Señor y la Puñalada Despacio
- **Archivo:** `game/audio/bgm/bgm_a6c_tienda_punalada.ogg`
- **Escenografía:** Campamento demoníaco, la decisión silenciosa de Sera, la tienda llena de papeles y tinta, la puñalada a Kazuki en el cuerpo de Vorgath repetida despacio y el llanto sin ruido de Sera en el suelo (`a6c_e2_1`–`a6c_e2_4`, `a6c_e3_1`, `a6c_e3_2`).
- **Ficha:** 54 BPM · Fa# menor · 2:50 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Espada y Viento + Trámite.
- **Intención dramática:** El clímax emocional más desgarrador de toda la novela. Matar al único hombre que te miró sin piedad para detener el infierno; intimidad rota, papel, sangre y un llanto que no hace sonido.

```text
Create an excruciatingly intimate, heartbreaking chamber tragedy BGM depicting a woman slowly walking into her lover's war tent to stab him in the back to end a war, collapsing afterward into silent weeping.
Tempo: painfully slow, suspended 54 BPM in F# minor.
Instrumentation: an exposed solo violin and solo cello locked in a devastating, fragile duet—bow pressure trembling on the edge of breaking; ultra-sparse single felt piano notes falling like slow tears or drops of ink; faint trembling low contrabass drone holding breathless suspense; and long, raw silences between phrases.
Mood & texture: devastating love twisted by mercy and murder, lamp oil and parchment, trembling hands, suffocating intimacy, silent tears with no witness.
Structure: slow, aching emotional arc that peaks softly in a single broken dissonant chord before crumbling into quiet desolation, seamless loop.
Constraints: strictly instrumental, no vocals, no percussion, no big cinematic brass or melodramatic percussion hits.
```

### 6c.3 `bgm_a6c_tratado_en_liria` — El Tratado sobre las Ruinas de Liria
- **Archivo:** `game/audio/bgm/bgm_a6c_tratado_en_liria.ogg`
- **Escenografía:** Cueva de basalto de los demonios sin Señor, cuartel de Romelia en Ashwick, la mesa improvisada en las ruinas quemadas de Liria, lectura de cláusulas y la mano temblorosa de Sera firmando (`a6c_e4_1`–`a6c_e4_5`).
- **Ficha:** 68 BPM · Re dórico / menor · 2:35 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Trámite + Campana Rota + Espada y Viento.
- **Intención dramática:** Diplomacia exhausta sobre ceniza mojada donde nadie gana. Romelia leyendo cláusulas como un inventario y Sera firmando un mundo que odia para que deje de arder.

```text
Create an austere, solemn diplomatic chamber BGM set around a makeshift wooden door-table in the burned ruins of a village as exhausted demon and human survivors negotiate and sign a bitter peace treaty.
Tempo: measured, dry 68 BPM in D Dorian / minor.
Instrumentation: a bare, dignified viola da gamba and solo cello playing sober Renaissance-chamber counterpoint; quiet dry baroque lute plucks marking clauses like an inventory; faint weathered reed organ chords echoing a burned village church; and subtle wind moving across ash.
Mood & texture: weary pragmatism, scorched stone, ink and trembling fingers, peace signed without joy or forgiveness—only survival and exhaustion.
Structure: sober, dignified chamber seamless loop with quiet gravitas for long diplomatic dialogue.
Constraints: strictly instrumental, no vocals, no percussion, no celebratory major key fanfares.
```

### 6c.4 `bgm_a6c_epilogo_la_que_firma` — Epílogo: La que Firma (Ashwick, Seis Meses Después)
- **Archivo:** `game/audio/bgm/bgm_a6c_epilogo_la_que_firma.ogg`
- **Escenografía:** Ashwick seis meses después — mercado sin esclavos, gremio que ya no caza demonios, carretas de grano y Sera viva, rota y sola mirando el puente (`a6c_e5_1`).
- **Ficha:** 60 BPM · Fa# dórico / La mayor velado · 2:45 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Espada y Viento.
- **Intención dramática:** El motivo de Sera de Puerto Viento, ahora menos cortante y más cansado, mirando una paz imperfecta y cotidiana que costó todo. Cierre sobrio y adulto.

```text
Create a quiet, melancholic yet gently enduring epilogue BGM set six months after a devastating war in a frontier trade town slowly returning to ordinary life, focusing on a scarred woman who survived to sign the peace.
Tempo: unhurried 60 BPM in F# Dorian softening subtly toward veiled A major.
Instrumentation: a tender, weathered solo viola revisiting a familiar broken motif now calmer and more resolved; delicate close-mic felt piano chords; warm acoustic nylon-string guitar arpeggios; and a hushed low cello bed providing quiet stability.
Mood & texture: bruised calm, grain carts crossing an old bridge, lingering grief alongside quiet survival, unsentimental dignity, no winners—only tomorrow.
Structure: warm-gray, understated closing seamless loop with a soft, deeply human emotional exhale.
Constraints: strictly instrumental, no vocals, no drums, no triumphant orchestral swell.
```

---

## Arco 7 — Finales Malos (`7-finales-malos.md`)

### 7.1 `bgm_a7_cadalso_y_jaula` — El Cadalso de Feria, la Jaula de Ashwick y el Patio de Ejecución
- **Archivo:** `game/audio/bgm/bgm_a7_cadalso_y_jaula.ogg`
- **Escenografía:** Final Malo 1 (vestíbulo de Liria, sótano de la taberna, cadalso de feria), Final Malo 2 (jaula de fieras y cadalso de piedra de Ashwick) y Final Malo 5 (derrota en Brumalbajo, tienda de Varga y ejecución al amanecer) (`a7_e1_1`–`a7_e1_4`, `a7_e2_1`–`a7_e2_3`, `a7_e5_1`–`a7_e5_3`).
- **Ficha:** 58 BPM · Do menor · 2:20 min · Loop: Sí · Intensidad: 3/5 · Leitmotivs: Trámite + Campana Rota.
- **Intención dramática:** La ejecución sin gloria: soldados cansados que miran la hora, madera de feria, hierro de jaula y el final frío de un criminal atrapado.

```text
Create a grim, claustrophobic dark-medieval execution and imprisonment BGM for bad endings involving iron cages, cold cellar captivity, and unceremonious dawn gallows.
Tempo: plodding, inexorable 58 BPM in C minor.
Instrumentation: a dry, dead-sounding muted military drum tapping a sparse execution cadence; heavy bowed contrabass and rusted-metal bowed percussion drones; bleak low bassoon tones; and a single dull iron bell tolling flatly like an indifferent clock.
Mood & texture: cold damp stone, iron bars, numb humiliation, dawn mist over a wooden gallows, routine death with zero epic glamour.
Structure: suffocating, fatalistic seamless loop that conveys the slow closing of a trap.
Constraints: strictly instrumental, no vocals, no heroic resistance music, no cheap horror jump scares.
```

### 7.2 `bgm_a7_barranco_y_crater_fin` — El Barranco Seco y el Borde del Cráter
- **Archivo:** `game/audio/bgm/bgm_a7_barranco_y_crater_fin.ogg`
- **Escenografía:** Final Malo 3 (camino de la costa, barranco seco nocturno donde Sera llega demasiado tarde) y Final Malo 4 (descubiertos en el salón de Rikarisu, la sala de debajo y abandonados al viento en el borde del cráter) (`a7_e3_1`–`a7_e3_3`, `a7_e4_1`–`a7_e4_3`).
- **Ficha:** 52 BPM · Mi frigio · 2:25 min · Loop: Sí · Intensidad: 2/5 · Leitmotivs: Espada y Viento + Cráter.
- **Intención dramática:** Morir bajo un cielo que no es el tuyo, mientras el viento seco del Continente Demoníaco termina el trabajo. Desolación terminal y ternura inútil demasiado tarde.

```text
Create a desolate, terminal dark-ambient elegy BGM for tragic bad endings on a dry moonlit demon-continent ravine and the windswept rim of a bottomless volcanic crater.
Tempo: fading 52 BPM in E Phrygian.
Instrumentation: lonely desert-ash wind blended into hollow low string drones; a dying solo cello playing sparse downward phrases that lose strength and fade into silence; faint fragile viola echoes (representing a rescue arriving too late); and deep cavernous crater resonance below.
Mood & texture: bleeding out under an alien moon, cold wind finishing the job, utter abandonment, bleak terminal sorrow.
Structure: sparse, ebbing seamless loop that feels like warmth slowly leaving a body.
Constraints: strictly instrumental, no vocals, no percussion, no dramatic battle elements.
```

### 7.3 `bgm_a7_locura_dos_voces` — Locura Final: Dos Voces en un Hueso
- **Archivo:** `game/audio/bgm/bgm_a7_locura_dos_voces.ogg`
- **Escenografía:** Final Malo 6 — Entre el cuerpo de Vorgath y el cuerpo de Eberardo, en ninguna parte; el cuerpo vacío hallado en el suelo del cráter (`a7_e6_1`, `a7_e6_2`).
- **Ficha:** Polirritmia desfasada (60 BPM contra 73 BPM) · Atonal / microtonal · 2:20 min · Loop: Sí · Intensidad: 4/5 · Leitmotivs: Trámite + Campana Rota + Cráter (deformados).
- **Intención dramática:** Horror lovecraftiano puro de disolución de la identidad. El zumbido fluorescente de Tokio, la campana rota de Eberardo y el pulso del cráter chocan desfasados hasta que ya no queda ninguna persona dentro del cuerpo.

```text
Create a deeply unsettling Lovecraftian psychological-dissolution dark ambient BGM depicting two souls trapped and fracturing inside a single broken demon body until neither identity remains.
Tempo: disorienting drifting polyrhythm (a sterile 60 BPM mechanical click clashing against an unsteady 73 BPM organic pulse), atonal with microtonal pitch drift.
Instrumentation: a distorted distant fluorescent hum colliding with a warped, detuned medieval church bell; fractured out-of-sync felt piano fragments and dissonant violin sul ponticello glissandos; deep cavernous sub-bass pressure waves; and eerie ghostly reverse-reverb string swells.
Mood & texture: identity collapse, auditory hallucination, nowhere and no-time, cosmic madness, two voices trapped inside one bone fading into static emptiness.
Structure: hypnotic, uncanny seamless loop that subtly shifts phase so the listener loses all sense of ground.
Constraints: strictly instrumental, no vocals or intelligible speech, no harsh ear-piercing digital noise—keep the madness organic, eerie, and listenable while reading.
```

---

## 4. Referencia rápida de mapeo por escena (Ren'Py)

| Arco | Escenas (`game/scripts/`) | Pista BGM asignada |
|---|---|---|
| Menú / Decisiones | Menú principal / Decisiones críticas | `bgm_00_menu_ceniza_y_corona` / `bgm_00_silencio_tenso` |
| **Arco 0** | `a0_e1_1`–`a0_e1_4`, `a0_e2_3`–`a0_e2_4` | `bgm_a0_celda_y_tramites` |
| **Arco 0** | `a0_e2_1`–`a0_e2_2` | `bgm_a0_tokio_viajero` |
| **Arco 0** | `a0_e3_1`–`a0_e3_3` | `bgm_a0_corredor_y_horca` |
| **Arco 0** | `a0_e4_1` | `bgm_a0_el_umbral` |
| **Arco 1** | `a1_e1_1`–`a1_e2_5` | `bgm_a1_camino_y_ermita` |
| **Arco 1** | `a1_e3_1`–`a1_e4_1` | `bgm_a1_casa_de_liria` |
| **Arco 1** | `a1_e4_2`–`a1_e4_6` | `bgm_a1_noche_y_silencio` |
| **Arco 1** | `a1_e5_1`–`a1_e5_3` | `bgm_a1_la_campana_aldea` |
| **Arco 1** | `a1_e6_1`–`a1_e6_3` | `bgm_a1_huida_brumalbajo` |
| **Arco 2** | `a2_e1_1`–`a2_e1_6` | `bgm_a2_valle_y_vado` |
| **Arco 2** | `a2_e2_1`–`a2_e2_5`, `a2_e2_7`, `a2_e6_1`, `a2_e6_4` | `bgm_a2_ashwick_mercado` |
| **Arco 2** | `a2_e2_6`, `a2_e3_1`–`a2_e3_7`, `a2_e5_1`–`a2_e5_5` | `bgm_a2_gremio_y_taberna` |
| **Arco 2** | `a2_e4_1`–`a2_e4_5` | `bgm_a2_el_garm_caza` |
| **Arco 2** | `a2_e5_6`, `a2_e6_3` | `bgm_a2_camino_salinas` |
| **Arco 3** | `a3_e1_1`–`a3_e1_3` | `bgm_a3_zanto_y_cruce_mar` |
| **Arco 3** | `a3_e1_4`, `a3_e2_1`, `a3_e3_3` | `bgm_a3_puerto_viento_puente` |
| **Arco 3** | `a3_e2_2`–`a3_e2_3`, `a3_e3_1`–`a3_e3_2` | `bgm_a3_salvamento_sera` |
| **Arco 3** | `a3_e4_1`–`a3_e4_4` | `bgm_a3_cueva_pasado_sera` |
| **Arco 3** | `a3_e5_1`–`a3_e5_4` | `bgm_a3_carretera_ceniza_tierras` |
| **Arco 3** | `a3_e6_1`–`a3_e7_5` | `bgm_a3_primer_banquete_ojos` |
| **Arco 4** | `a4_e1_1`–`a4_e1_6` | `bgm_a4_llanuras_gaslow_duelos` |
| **Arco 4** | `a4_e2_1`–`a4_e2_3` | `bgm_a4_crater_rikarisu` |
| **Arco 4** | `a4_e3_1`–`a4_e4_3` | `bgm_a4_corte_de_vorgath` |
| **Arco 4** | `a4_e5_1`–`a4_e6_3` | `bgm_a4_la_punalada_transposicion` |
| **Arco 4** | `a4_e7_1`–`a4_e7_3` | `bgm_a4_amantes_de_ceniza` |
| **Arco 5** | `a5_e1_1`–`a5_e1_3`, `a5_e7_1` | `bgm_a5_consejo_contabilidad` |
| **Arco 5** | `a5_e2_1`–`a5_e2_5` | `bgm_a5_primera_aldea_ocupacion` |
| **Arco 5** | `a5_e3_1`–`a5_e3_3` | `bgm_a5_millishion_coalicion` |
| **Arco 5** | `a5_e4_1`–`a5_e4_3` | `bgm_a5_romelia_logistica` |
| **Arco 5** | `a5_e5_1`–`a5_e5_3` | `bgm_a5_batalla_brumalbajo` |
| **Arco 5** | `a5_e6_1`–`a5_e6_2` | `bgm_a5_fortaleza_piedra_nieve` |
| **Arco 6** | `a6_e1_1`–`a6_e2_3` | `bgm_a6_palacio_asura_corona` |
| **Arco 6** | `a6_e3_1`–`a6_e3_3` | `bgm_a6_resistencia_y_sombra` |
| **Arco 6** | `a6_e4_1`–`a6_e5_3` | `bgm_a6_eternidad_y_notas` |
| **Arco 6b** | `a6b_e1_1`–`a6b_e1_4` | `bgm_a6b_convocacion_catedral` |
| **Arco 6b** | `a6b_e2_1`–`a6b_e2_4` | `bgm_a6b_cuartel_y_sabia` |
| **Arco 6b** | `a6b_e3_1`–`a6b_e3_4` | `bgm_a6b_campana_tarem_desfiladero` |
| **Arco 6b** | `a6b_e4_1`–`a6b_e4_6` | `bgm_a6b_asalto_trono_final` |
| **Arco 6b** | `a6b_e5_1`–`a6b_e5_4` | `bgm_a6b_luz_que_cuesta` |
| **Arco 6c** | `a6c_e1_1`–`a6c_e1_5` | `bgm_a6c_paso_del_lamento` |
| **Arco 6c** | `a6c_e2_1`–`a6c_e3_2` | `bgm_a6c_tienda_punalada` |
| **Arco 6c** | `a6c_e4_1`–`a6c_e4_5` | `bgm_a6c_tratado_en_liria` |
| **Arco 6c** | `a6c_e5_1` | `bgm_a6c_epilogo_la_que_firma` |
| **Arco 7** | `a7_e1_*`, `a7_e2_*`, `a7_e5_*` | `bgm_a7_cadalso_y_jaula` |
| **Arco 7** | `a7_e3_*`, `a7_e4_*` | `bgm_a7_barranco_y_crater_fin` |
| **Arco 7** | `a7_e6_1`–`a7_e6_2` | `bgm_a7_locura_dos_voces` |
