# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['src/gui.py'],
    pathex=['.'],
    binaries=[
        ('/usr/local/lib/python3.10', '.'),
    ],
     datas=[
        ('data/config.json', 'data'),
        ('data/icons/', 'data/icons'),
        ('src/resourceManager.py', 'src'),
    ],
    hiddenimports=['PIL._tkinter_finder',
                   'src.newsApi',
                   'src.processNewsData', 
                   'src.processWeatherData',
                   'src.resourceManager', 
                   'src.utils', 
                   'src.weatherApi',
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='LeWeather',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='LeWeather',
)
