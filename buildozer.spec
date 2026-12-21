[app]
title = На связи
package.name = nasvyazi
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,json
version = 1.0
requirements = python3==3.13.9,hostpython3==3.13.9,kivy==2.3.1,plyer,charset-normalizer==2.1.1
orientation = portrait
fullscreen = 0
android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True
android.api = 35
android.minapi = 24
android.prebuild_install = pip install --no-binary :all: charset_normalizer
exclude_modules = charset_normalizer, cchardet

[buildozer]
log_level = 2
