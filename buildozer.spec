[app]

# Informations de l'application
title = Horloge Analogique
package.name = horlogeanalogique
package.domain = org.example

# Code source (le point d'entrée doit s'appeler main.py)
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_dirs = bin,.buildozer,.github,venv

version = 1.0

# Dépendances Python
requirements = python3,kivy==2.3.0

# Affichage
orientation = portrait
fullscreen = 0

# Permissions (aucune nécessaire pour une horloge)
android.permissions =

# Android
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]

# 0 = erreurs seulement, 1 = infos, 2 = debug
log_level = 2
warn_on_root = 1
