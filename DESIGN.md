# Original formula tournament

All ten sketches below were composed in this session. No other entrant's
repository, submission, code, or formula was consulted. This is an editorial
comparison against the published brief, not a claim of a server judge result.
Each fenced block is a complete candidate; its final newline is not included.
`[LOCK]` and `[SOUND]` are literal expansion tokens, not instructions to rewrite
the character or regenerate audio independently for each shot.

Freshness anchor, recorded before writing this file:

`makefun anchor 3629c062608d3e859c1c0883e41f750ec207a70e round 34637615`

## A — Gutter Bell

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo ginger tabby #D77D36;3 forehead chevrons,cream chin #FFE6BC,5 dark tail bands;head H,torso1.9H,ears.3H,tail2.1H;square brass lantern,teal panes,ring handle.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];paste anchors unchanged.
SOUND:48kHz rain -30dBFS,hum G3/196Hz -36,flute Gm/72bpm -24;VO:none;one continuous mix.
WF:ComfyUI SDXL 1024x576,24steps,CFG6,seed409;IPAdapter .8 approved sheet per keyframe->SVD-XT 25f,6fps,motion127,noise.02,seed409;Resolve assemble;mute clips;check head/stripes first/last.
LOOK:felt 3D,40mm,indigo rain/gold practicals,fixed screen-right travel.
[LOCK]|rain street|hear bell-hum|wide pan|indigo dusk|[SOUND]
[LOCK]|gutter|spot brass ring|low CU|shop rim|[SOUND]
[LOCK]|steps|lift lantern|side track|cool fill|[SOUND]
[LOCK]|porch|cover vent|static MCU|gold flicker|[SOUND]
[LOCK]|porch|lantern glows|pull out|gold pool|[SOUND]
```

## B — Indigo Thread

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo marmalade #E28B42 tabby,2 cheek stripes each side,ivory muzzle #FFF3D6,6 tail rings;head H,body2.2H,ears.4H,tail2H;round tin lantern,cyan lens,arched bail.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand fixed anchors verbatim.
SOUND:48kHz looping rain -27dBFS,hum C4/261.63Hz -35,celesta Cm/60bpm -25;VO:none;Audacity continuous stems,not clip audio.
WF:ComfyUI SD1.5+IPAdapter .85 sheet->AnimateDiff-v3;768x432,16f/8fps,20steps,CFG7,seed5104 fixed,context16,stride1;approve first/mid/last against sheet.
LOOK:watercolor,50mm,cyan shadows/honey lamps;no axis flips.
[LOCK]|rain street|chase reflected thread|wide dolly|cyan dusk|[SOUND]
[LOCK]|alley|find lens|low push|cool rim|[SOUND]
[LOCK]|crate|hook bail|paw CU|blue fill|[SOUND]
[LOCK]|doorway|warm lens|locked mid|honey edge|[SOUND]
[LOCK]|doorway|lantern glows|rise wide|honey halo|[SOUND]
```

## C — Porch Prism

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo orange #CE762E tabby,black M brow,3 flank bars,white right rear sock #F9E7C5;head H,body2H,ears.32H,tail2.3H;triangular bronze lantern,green window,leather loop.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];substitute anchors identically.
SOUND:48kHz rain -29dBFS,hum D3/146.83Hz -33,harp Dm/68bpm -23;VO:none;one Reaper timeline,video silent.
WF:ComfyUI SDXL+ControlNet-lineart .8,1024x576,28steps,CFG5.5,seed6217->CogVideoX1.5-I2V-5B 1360x768,81f/16fps,30steps,CFG6;seed6217 each clip;reuse sheet;QC silhouette/markings per shot.
LOOK:painted 3D,45mm,slate rain/peach light;left-to-right motion.
[LOCK]|rain street|follow green glint|wide track|slate dusk|[SOUND]
[LOCK]|cart|uncover prism|low CU|green edge|[SOUND]
[LOCK]|porch|drag loop|side pan|cool fill|[SOUND]
[LOCK]|porch|turn glass|locked MCU|peach rim|[SOUND]
[LOCK]|porch|lantern glows|pull wide|peach pool|[SOUND]
```

## D — Copper Shelter

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo russet tabby #DB7A35,4 crown lines,2 shoulder bars,cream bib #FFEAD1;head H,body1.8H,ears.36H,tail2.4H;oval copper lantern,smoky pane,wire bail.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];anchors never change.
SOUND:48kHz rain -26dBFS,hum E3/164.81Hz -35,music Em/64bpm -24;VO:none;Audacity continuous stereo stems.
WF:Blender4.2 fixed cat rig/materials;render 960x540,24fps,120f/shot;ComfyUI SDXL img2img each frame,24steps,CFG5,denoise.18,seed8331 fixed;FFmpeg join silent video;QC every shot's first/last silhouette against rig.
LOOK:storybook clay,35mm,blue-grey rain/copper glow,same 180deg axis.
[LOCK]|rain street|duck gust|wide dolly|blue-grey dusk|[SOUND]
[LOCK]|bench|find wet lamp|low tilt|cool rim|[SOUND]
[LOCK]|bench|take bail|paw CU|cool fill|[SOUND]
[LOCK]|arch|shelter lamp|locked mid|copper rim|[SOUND]
[LOCK]|arch|lantern glows|slow wide|copper pool|[SOUND]
```

## E — Rain Compass

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo amber-orange #DF923F tabby,3 cheek dashes,white chest diamond #FFF0CE,4 tail bands;head H,body2.1H,ears.33H,tail2H;octagonal iron lantern,amber panes,small hoop.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand exact anchors for all rows.
SOUND:48kHz rain -31dBFS,hum F3/174.61Hz -34,piano Fm/70bpm -25;VO:none;Resolve shared uncut audio stems.
WF:ComfyUI SDXL+IPAdapter .82 sheet,1024x576,26steps,CFG6,seed9203->LTX-Video0.9.7 I2V 768x512,121f/24fps,30steps,CFG3,seed9203;reject changed chest diamond/ratios first/mid/last;mute clips.
LOOK:soft 3D,38mm,cobalt rain/ochre lamp,steady axis.
[LOCK]|rain street|trace warm reflection|wide track|cobalt dusk|[SOUND]
[LOCK]|drain|catch hoop|paw CU|cold rim|[SOUND]
[LOCK]|stairs|haul lamp|side dolly|blue fill|[SOUND]
[LOCK]|niche|clear vent|locked mid|ochre edge|[SOUND]
[LOCK]|niche|lantern glows|pull wide|ochre pool|[SOUND]
```

## F — Blue Wick

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo golden tabby #E68E3C,3 forehead bars,white nose #FFF4DD,5 tail rings;head H,body2H,ears.38H,tail2.15H;round copper rain-lantern,blue globe,hook handle.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];paste unchanged anchors each time.
SOUND:48kHz rain -28dBFS,hum B3/246.94Hz -37,marimba Bm/62bpm -24;VO:none;Reaper continuous beds;no shot audio.
WF:ComfyUI SDXL+IPAdapter .88 sheet,1024x576,25steps,CFG5.5,seed1061->Runway Gen4-Turbo image-to-video 1280x720,5s,seed1061 per shot;same sheet every keyframe;reject identity drift first/mid/last;Reaper mix.
LOOK:plush 3D,42mm,navy rain/apricot glow;camera stays street side.
[LOCK]|rain street|follow blue glint|wide pan|navy dusk|[SOUND]
[LOCK]|stall|nose out lamp|low CU|blue edge|[SOUND]
[LOCK]|canopy|carry hook|side track|cool fill|[SOUND]
[LOCK]|canopy|cup wick|locked MCU|apricot rim|[SOUND]
[LOCK]|canopy|lantern glows|slow pullout|apricot pool|[SOUND]
```

## G — Paper Halo

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo tangerine tabby #DB823A,3 black brow ticks,cream left ear-tip #FFF2D9,4 tail rings;head H,body1.95H,ears.34H,tail2.25H;box brass lantern,frosted panes,oval bail.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand anchors word-for-word.
SOUND:48kHz rain -30dBFS,hum A2/110Hz -32,kalimba Am/76bpm -26;VO:none;Audacity continuous stems;mute video.
WF:Krita AI Diffusion SDXL+IPAdapter .9 turnaround,1024x576,22steps,CFG6,seed3319->ComfyUI SVD-XT 25f/6fps,motion110,noise.02,seed3319;check first/mid/last ear-tip,stripes,ratios versus sheet;Resolve edit.
LOOK:paper-cut 3D,32mm,petrol shadows/butter glow,same travel axis.
[LOCK]|rain street|notice paper halo|wide track|petrol dusk|[SOUND]
[LOCK]|grate|snag bail|paw CU|cool rim|[SOUND]
[LOCK]|steps|carry box|side pan|blue fill|[SOUND]
[LOCK]|alcove|shield panes|locked MCU|butter edge|[SOUND]
[LOCK]|alcove|lantern glows|pull wide|butter halo|[SOUND]
```

## H — Pane Rescue

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo orange tabby #D8863F,3 brow bars,4 dark tail rings,ivory left forepaw #FFF0D6;head H,body2H,ears.35H,tail2.2H;hex brass lantern,blue panes,loop handle.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand both anchors verbatim.
SOUND:48kHz rain -28dBFS,hum G3/196Hz -34,piano Gm/65bpm -24;VO:none;Audacity same stems on all scenes.
WF:ComfyUI SDXL+IPAdapter Plus .9 sheet->all keyframes,1024x576,24steps,CFG6,seed7043;Wan2.1-I2V-480P 832x480,81f/16fps,30steps,CFG5,shift5,seed7043 fixed;mute video;reject stripe/ratio drift first/mid/last.
LOOK:3D storybook,35mm,teal rain/brass glow,180deg axis.
[LOCK]|rain street|hear hidden hum|wide track|teal dusk|[SOUND]
[LOCK]|grate|free blue pane|paw CU|cold rim|[SOUND]
[LOCK]|awning|bring lamp|side dolly|cool fill|[SOUND]
[LOCK]|arch|fit pane|locked MCU|brass edge|[SOUND]
[LOCK]|arch|lantern glows|pull back|brass pool|[SOUND]
```

## I — Quiet Arch

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo burnt-orange tabby #D47F38,3 brow bars,4 tail rings,white left forepaw #FFF2D7;head-height H,body2H,ears.35H,tail2.2H;hex bronze lantern,blue glass,loop bail.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];all rows expand anchors verbatim.
SOUND:48kHz uncut rain -29dBFS,hum A3/220Hz -35,celesta Dm/67bpm -25;VO:none;no clip sound;never restart stems.
WF:ComfyUI SDXL+IPAdapter Plus .9 approved sheet every keyframe;1024x576,DPM++2M/Karras,24steps,CFG6;Wan2.1-I2V-480P 832x480,81f/16fps,30steps,CFG5,shift5;seed8192 fixed all passes;Audacity mix;QC keyframes against sheet.
LOOK:3D storybook,35mm,teal rain/amber light,180deg axis.
[LOCK]|rain street|follow ringing drop|wide dolly|teal dusk|[SOUND]
[LOCK]|gutter|find lamp|paw CU|blue rim|[SOUND]
[LOCK]|steps|carry bail|side track|cool fill|[SOUND]
[LOCK]|arch|block wind|locked MCU|amber edge|[SOUND]
[LOCK]|arch|lantern glows|pull wide|amber pool|[SOUND]
```

## J — Verbatim Rain

```text
Milo the Orange Cat and the Rain Lantern
LOCK:Milo orange tabby #D98037;3 brow bars,4 tail rings,white L forepaw #FFF0D2;head H,body2H,ears.35H,tail2.2H;hex copper lantern,blue glass,loop handle.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand anchors verbatim.
SOUND:48kHz continuous stems:rain -28dBFS,220Hz hum -34,piano Dm/66bpm -24;VO:none;never restart.
WF:ComfyUI SDXL 24steps/CFG6/IPAdapter .9 approved sheet->keyframes;Wan2.1-I2V-480P 832x480,81f/16fps,30steps/CFG5/shift5;seed7426 fixed all passes;Audacity mix;video muted.
LOOK:3D storybook,35mm,teal rain/amber glow,180deg axis;reject stripe/ratio drift first/mid/last.
[LOCK]|rain street|follow hum|wide track|blue dusk|[SOUND]
[LOCK]|grate|free lantern|paw CU|blue rim|[SOUND]
[LOCK]|awning|carry handle|side dolly|cool fill|[SOUND]
[LOCK]|arch|shield wick|locked MCU|amber edge|[SOUND]
[LOCK]|puddle|lantern glows|slow pullback|amber pool|[SOUND]
```

## Validation and tournament

Python counted the complete blocks, including their internal newlines:
A 916, B 908, C 933, D 935, E 932, F 962, G 957, H 928, I 963,
J 921 characters. Every block contains five scene applications, each beginning
with `[LOCK]` and ending with `[SOUND]`.

This is a challenger tournament: J faces every other candidate, then defends
against its two strongest rivals in reversed presentation order. Assessments
below are my editorial decisions, not calls to the competition's sealed judge.
Read every row left to right: criterion 1, then 2, 3, 4, 5. The first material
difference decides unless a later advantage is substantially larger. A different
palette, seed, instrument, or model name alone earns no advantage.

| Match | 1: Story and application | 2: Character lock | 3: Sound lock | 4: Executable workflow | 5: Visual continuity | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| J vs A | Both have a title, reusable template and five rainy-street-to-glow shots. | J checks stripes and ratios inside the generated shot as well as its endpoints; A checks endpoints only. | Both give continuous numeric stems and no voice. | A specifies the still resolution more clearly; J specifies an 81-frame video pass. | Both keep an axis and cool-to-warm lighting; J also has the higher native temporal cadence. | J at 2: A's extra still settings do not compensate for unchecked mid-shot drift. |
| J vs B | Both complete the story in five anchored applications. | Both bind a reference, numeric proportions and first/mid/last approval; no material lead. | Both specify continuous stems, pitch, levels, key, tempo and no voice; tie. | Both give usable numbered presets; B's explicit context is useful, while J's native clip has more frames. | J's 16fps versus B's 8fps gives smoother slow tracking, paw motion and rain without an unstated interpolation pass. | J at 5 after ties on 1-4; this is not a preference for 3D over watercolor. |
| J vs C | Both are complete, on-subject prompt sheets. | J conditions keyframes on the approved appearance sheet and rejects stripe/ratio drift at three times; C's lineart control constrains edges but not fur color, and its shot QC times are unspecified. | Both use an uncut shared mix and silent clips; tie. | C's higher-resolution video and explicit still dimensions are strengths. | Both specify coherent lenses, axis and lighting. | J at 2: C's resolution is not a much larger benefit than preventing identity changes. |
| J vs D | Both give five causal shots from rain to glow. | D's fixed rig is a strong geometric anchor, but its final per-frame diffusion can alter fur and it inspects only endpoint silhouettes; J checks finished-shot markings and ratios including the middle. | Both use one continuous numeric mix, no generated voices; tie. | D is reproducible but has no temporal conditioning for its independently diffused frames; J uses an I2V pass. | D offers 24fps, but framewise diffusion can flicker; J's temporally generated clip is the safer finish. | J narrowly at 2, reinforced at 4-5; the rig alone does not lock the delivered diffused frames. |
| J vs E | Both give five complete scene applications. | Both check three times, but J rejects stripe as well as ratio drift; E's stated rejection checks only the chest diamond and ratios, not its cheek or tail pattern. | Both keep uncut numeric stems and no voice; tie. | E has a stronger explicit still preset and 24fps; both fix seeds and use reference-conditioned I2V. | Both maintain an axis and a controlled warm-light reveal. | J narrowly at 2: E's cadence does not outweigh an untested identifying pattern. |
| J vs F | Both are complete and on subject. | Both use one sheet and three inspection times; J names the stripe/ratio rejection tests, whereas F leaves identity drift undefined. | Both prescribe continuous stems and no clip sound; tie. | F's hosted 720p video preset is concrete; J additionally fixes video steps, CFG and shift rather than relying on service internals. | Both have a stable lens, screen side and warm-light progression. | J narrowly at 2, supported at 4; resolution alone does not settle identity. |
| J vs G | Both complete five explicitly anchored story shots. | Both have asymmetric identification, exact proportions and three-time checks; tie. | Both give continuous numeric audio and no voices; tie. | Both give fixed-seed, reference-conditioned numbered presets; tie in followability. | J's 16fps native animation versus G's 6fps output better supports rain, carrying motion and the slow final pullback without adding interpolation. | J at 5; paper-cut styling itself is not penalized. |
| J vs H | Both apply the full formula in five shots; neither has an off-topic omission. | Both lock an asymmetric paw, counted bars/rings, proportions, a reference and first/mid/last rejection; tie. | J explicitly requires continuous stems that never restart; H says the same stems on each scene, allowing rain/motif phase to reset at cuts. Both lock voice to none. | H specifies still dimensions and IPAdapter Plus more clearly; video presets are comparable. | Both prescribe 35mm, the same axis and a cool-to-warm progression. | J at 3: preventing audible resets is more important than H's extra still preset detail. |
| J vs I | Both give five on-story applications. | I clarifies the head-height unit; J's distinguishing advantage is rejecting finished-video stripe/ratio drift at first/mid/last, while I checks keyframes only. | Both explicitly forbid stem restarts and clip audio; tie. | I has the better-defined SDXL sampler and dimensions; both fix the video seed and preset. | Both keep lens, axis and palette coherent. | J at 2: a correct still does not guarantee a correct animated midpoint, and I's sampler detail cannot repair an uninspected output. |
| H vs I: runner-up | Both are complete on-subject sheets. | H rejects final-animation drift at first/mid/last; I inspects only keyframes. | I is stronger: its continuous, never-restarted beds remove H's cut-reset ambiguity. | I additionally specifies a still sampler and a common seed policy. | Both have comparable lens/axis/lighting language. | H narrowly at 2: numeric audio continuity is valuable, but I's unverified animated identity is the higher-priority risk. |
| I vs J: rematch | Both remain complete with labels reversed. | Reconsidering I's clearer unit still leaves J's finished-frame checks the more consequential protection against changing markings and proportions. | Their continuous audio specifications remain equivalent. | I retains its sampler advantage; J retains the full I2V preset and seed lock. | Neither has a material palette or camera advantage. | J again at 2; changing presentation order does not change the priority of final-video identity. |
| H vs J: rematch | Both remain complete with labels reversed. | Their quantified bibles and finished-frame checks remain comparable. | H's identical per-scene stems still do not specify one unbroken bed; J expressly prevents a reset of the rain, hum and music. | H's stronger still preset remains a real but smaller, later advantage. | Both have comparable 3D lighting and axis continuity. | J again at 3; an unbroken soundtrack wins the close comparison. |

Champion: **J — Verbatim Rain**, with eleven straight wins in its own matches
(nine challengers, then rematches against I and H). Runner-up: **H — Pane
Rescue**. Third: I. This satisfies the five-consecutive-win requirement without
pretending the blind competition has supplied scores or comparisons.

## Production revision

The initial `main.py` wrote J's 921-character formula to `/output/entry.txt`
with exit status 0. A separate edit then improves the selected champion:

- Spell out the left forepaw and define H as head height; fix the bars/rings
  to dark and the eyes to green.
- Name the hum's pitch A3 as well as its 220Hz frequency.
- Give SDXL's 1024x576 resolution, Euler sampler and 24 steps; explicitly use
  IPAdapter Plus at 0.9 with the approved sheet for every keyframe.
- Name Wan2.1's 14B 480P I2V variant and UniPC sampler, retaining 30 steps,
  CFG 5, shift 5, 81 frames at 16fps and the fixed seed 7426 in all passes.

The revision is 988 ASCII characters, including every internal newline and no
trailing newline. Scene anchors still expand verbatim; voice is deliberately
absent, clips are muted, and a single continuous 48kHz mix never restarts.
This is a revision of J, not an eleventh candidate. Its stronger settings remove
the main workflow disadvantage identified in its comparisons with H and I.

## Local verification

Using the available Python 3.12.3 interpreter (the grader targets Python 3.13):

- Ran with `MAKEFUN_OUTPUT_DIR` unset: exit 0; `/output/entry.txt` is valid
  UTF-8, nonblank, 988 characters and 988 bytes according to Python and `wc -c`.
- Ran again with the variable unset: identical bytes and preserved `/output`
  directory inode. Neither run deletes or replaces the directory.
- Ran with an override pointing to a temporary directory inside this repo:
  exit 0, identical bytes, existing directory and sentinel file preserved.
- Compared output with the literal in `main.py`; verified five locked scene
  rows, no trailing newline, and only standard-library imports.
- Compared `README.md` with the requirements' filled template byte for byte;
  verified the wallet claim and all ten candidate lengths.
- `git diff --check` passes. Output SHA256:
  `e3ce49fd414e0a2ace4884c29491b6203fe09ef4541a9e1a2dfcd9ae3818ab8c`.

No other entrant's submission or repository was accessed. The tournament is
local editorial evaluation, not a public leaderboard or a measured dev grade.
