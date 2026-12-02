"""Generate review evidence, never claim automated aesthetic approval."""
import json, subprocess, hashlib
from pathlib import Path
from fractions import Fraction
root=Path(__file__).resolve().parent
spec=json.loads((root/"storyboard-v21.json").read_text())
out=Path("delivery")
video=out/"LAB-001-v21-candidate.mp4"
meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(video)]))
s=next(x for x in meta["streams"] if x["codec_type"]=="video")
assert (s["width"],s["height"])==(spec["width"],spec["height"])
assert Fraction(s["r_frame_rate"])==spec["fps"] and s["codec_name"]=="h264"
assert abs(float(meta["format"]["duration"])-spec["duration_seconds"])<.3
assert not any(x["codec_type"]=="audio" for x in meta["streams"])
frames=out/"review-frames"; frames.mkdir(exist_ok=True)
for sec in spec["frames"]:
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(sec),"-i",str(video),"-frames:v","1","-vf","scale=360:640",str(frames/f"{sec:03d}s.png")],check=True)
from PIL import Image, ImageDraw
imgs=list(sorted(frames.glob("*.png")))
sheet=Image.new("RGB",(5*360,3*670),"#121310"); draw=ImageDraw.Draw(sheet)
for i,f in enumerate(imgs):
    x=i%5*360;y=i//5*670
    sheet.paste(Image.open(f),(x,y));draw.text((x+8,y+643),f.stem,fill="white")
sheet.save(out/"contact-sheet.png")
(out/"video.json").write_text(json.dumps(meta,indent=2))
(out/"review.json").write_text(json.dumps({"technical_gate":"PASS","scientific_gate":"see CI tests","editorial_gate":"PENDING","storyboard":spec,"sha256":hashlib.sha256(video.read_bytes()).hexdigest()},indent=2))
