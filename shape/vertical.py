#!/usr/bin/env python3
"""Vertical mode: patches the checkout during the build."""
import pathlib

APP = "source/mobile/android/app/src/main/"


def patch(file, old, new):
    path = pathlib.Path(file)
    text = path.read_bytes().decode("utf-8")
    assert old in text, f"{file}: not found: {old}"
    path.write_bytes(text.replace(old, new, 1).encode("utf-8"))


patch("Project.xml", 'width="1280" height="720"', 'width="720" height="1280"')
patch("Project.xml", '<window if="mobile" orientation="landscape"', '<window if="mobile" orientation="portrait"')
patch("source/Main.hx", "width: 1280,", "width: 720,")
patch("source/Main.hx", "height: 720,", "height: 1280,")
patch(APP + "AndroidManifest.xml", '"sensorLandscape"', '"sensorPortrait"')
patch(APP + "java/org/haxe/lime/GameActivity.java", "SCREEN_ORIENTATION_SENSOR_LANDSCAPE", "SCREEN_ORIENTATION_SENSOR_PORTRAIT")

PLAY = "source/states/PlayState.hx"
patch(PLAY, "initialMiddleScroll = ClientPrefs.data.middleScroll;", "shape.VerticalPlay.prefs();\n\t\tinitialMiddleScroll = ClientPrefs.data.middleScroll;")
patch(PLAY, "captureDefaultStrumPositions();", "shape.VerticalPlay.layout(this);\n\t\t\tcaptureDefaultStrumPositions();")
print("Vertical mode applied")
