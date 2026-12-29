#!/usr/bin/env python3
"""Turns a Plus Engine checkout into Shape Engine during the build. Credits are left untouched."""
import pathlib, re, runpy, shutil, subprocess

REPO = "ShapePlace/FNF-ShapeEngine"
PACKAGE = "com.shapeplace.shapeengine"
CODE = {".hx", ".kt", ".java", ".cpp", ".h"}
TEXT = CODE | {".json", ".xml"}


def rebrand(path):
    old = path.read_bytes().decode("utf-8")
    out = []
    for line in old.split("\n"):
        line = line.replace("com.leninasto.plusengine", PACKAGE)
        line = line.replace("com/leninasto/plusengine", PACKAGE.replace(".", "/"))
        line = re.sub(r"(Psych-Plus-Team|LeninAsto)/FNF-PlusEngine", REPO, line)
        line = line.replace("LeninAsto/LeninAsto.github.io/main/devnote.txt", REPO + "/shape/shape/devnote.txt")
        line = line.replace(REPO + "/refs/heads/main/gitVersion.txt", REPO + "/refs/heads/shape/gitVersion.txt")
        line = line.replace("/commits?per_page=1", "/commits?sha=shape&per_page=1")
        comment = path.suffix in CODE and line.lstrip().startswith(("//", "*", "/*"))
        credit = "plus_engine_by" in line or "Credits" in path.name or path.name == "credits.json"
        if not comment and not credit:
            line = line.replace("Plus Engine", "Shape Engine")
        out.append(line)
    new = "\n".join(out)
    if new != old:
        path.write_bytes(new.encode("utf-8"))


files = [pathlib.Path("Project.xml")]
for root in ("source", "assets/shared/languages"):
    files += [p for p in pathlib.Path(root).rglob("*") if p.suffix in TEXT]
for f in files:
    rebrand(f)

# Launcher stays in the code, but is skipped on start
launcher = pathlib.Path("source/mobile/android/app/src/main/kotlin/engine/launcher/EngineLauncherActivity.kt")
code = launcher.read_text(encoding="utf-8")
assert "if (!showLauncher) {" in code, "launcher line not found"
launcher.write_text(code.replace("if (!showLauncher) {", "if (!showLauncher || true) {"), encoding="utf-8")

# Android icons from shape-icon.png
if pathlib.Path("shape-icon.png").exists():
    if not shutil.which("convert"):
        subprocess.run("sudo apt-get update && sudo apt-get install -y imagemagick", shell=True, check=True)
    run = lambda *a: subprocess.run(["convert", *a], check=True)
    for name, small, big in (("mdpi", 48, 108), ("hdpi", 72, 162), ("xhdpi", 96, 216), ("xxhdpi", 144, 324), ("xxxhdpi", 192, 432)):
        out = f"art/icons/android/res/mipmap-{name}"
        for target, size, canvas in (("ic_launcher", small * 90 // 100, small), ("ic_launcher_foreground", big * 52 // 100, big)):
            run("shape-icon.png", "-trim", "+repage", "-resize", f"{size}x{size}", "-background", "none",
                "-gravity", "center", "-extent", f"{canvas}x{canvas}", f"PNG32:{out}/{target}.png")
        run("-size", f"{big}x{big}", "xc:white", f"PNG32:{out}/ic_launcher_background.png")
        run("-size", f"{big}x{big}", "xc:white", "(", f"{out}/ic_launcher_foreground.png", "-background", "black", "-flatten",
            "-channel", "R", "-separate", "+channel", "-level", "0,47%", ")", "-alpha", "off",
            "-compose", "CopyOpacity", "-composite", f"PNG32:{out}/ic_launcher_monochrome.png")
else:
    print("shape-icon.png not found, keeping the old icon")

# Portrait screen and vertical note layout
runpy.run_path("shape/vertical.py")

print("Shape Engine branding applied")
