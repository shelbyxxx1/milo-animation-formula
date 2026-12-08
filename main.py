import os
from pathlib import Path


FORMULA = """Milo the Orange Cat and the Rain Lantern
LOCK:Milo orange tabby #D98037,green eyes;3 dark brow bars,4 dark tail rings,white left forepaw #FFF0D2;head-height H,body2H,ears.35H,tail2.2H;hex copper lantern,blue glass,loop handle.
T=[LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND];expand anchors verbatim.
SOUND:48kHz continuous stems:rain -28dBFS,A3/220Hz hum -34,piano Dm/66bpm -24;VO:none;never restart.
WF:ComfyUI SDXL 1024x576,Euler24steps/CFG6,IPAdapter Plus .9 approved sheet->every keyframe;Wan2.1-I2V-14B-480P 832x480,81f/16fps,UniPC30steps/CFG5/shift5;seed7426 fixed all passes;Audacity mix;video muted.
LOOK:3D storybook,35mm,teal rain/amber glow,180deg axis;reject stripe/ratio drift first/mid/last.
[LOCK]|rain street|follow hum|wide track|blue dusk|[SOUND]
[LOCK]|grate|free lantern|paw CU|blue rim|[SOUND]
[LOCK]|awning|carry handle|side dolly|cool fill|[SOUND]
[LOCK]|arch|shield wick|locked MCU|amber edge|[SOUND]
[LOCK]|puddle|lantern glows|slow pullback|amber pool|[SOUND]"""


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
