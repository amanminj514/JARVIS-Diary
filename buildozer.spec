[app]
title = JARVIS
package.name = jarvis
package.domain = org.personal
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,ttf
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[android]
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
