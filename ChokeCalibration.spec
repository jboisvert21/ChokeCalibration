# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('core/data/0.8 Data.csv', 'core/data'), ('core/data/0.75 Data.csv', 'core/data'), ('core/data/0.84 Data.csv', 'core/data'), ('core/data/0.9 Data.csv', 'core/data'), ('core/data/1.0 Data.csv', 'core/data'), ('gui/resources/manufacturersheet.png', 'gui/resources')],
    hiddenimports=['pandas', 'numpy', 'matplotlib', 'matplotlib.backends.backend_qtagg'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ChokeCalibration',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
