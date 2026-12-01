import base64, io, os
from PIL import Image

src = Image.open(io.BytesIO(base64.b64decode(open("assets/logo.b64").read()))).convert("RGBA")
os.makedirs("www", exist_ok=True)
src.save("www/logo.png")

res = "android/app/src/main/res"
legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
fore = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
for d, s in legacy.items():
    folder = f"{res}/mipmap-{d}"
    os.makedirs(folder, exist_ok=True)
    im = src.resize((s, s), Image.LANCZOS)
    im.save(f"{folder}/ic_launcher.png")
    im.save(f"{folder}/ic_launcher_round.png")
    f = fore[d]
    canvas = Image.new("RGBA", (f, f), (0, 0, 0, 0))
    k = int(f * 0.66)
    lg = src.resize((k, k), Image.LANCZOS)
    canvas.paste(lg, ((f - k) // 2, (f - k) // 2), lg)
    canvas.save(f"{folder}/ic_launcher_foreground.png")

adaptive = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
"""
os.makedirs(f"{res}/mipmap-anydpi-v26", exist_ok=True)
for n in ("ic_launcher.xml", "ic_launcher_round.xml"):
    open(f"{res}/mipmap-anydpi-v26/{n}", "w").write(adaptive)
os.makedirs(f"{res}/values", exist_ok=True)
open(f"{res}/values/ic_launcher_background.xml", "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B1C36</color>\n</resources>\n')
print("icons written")
