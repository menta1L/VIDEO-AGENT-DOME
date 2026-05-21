# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['K:\\agent项目\\video_editor_agent\\src\\gui.py'],
    pathex=[],
    binaries=[],
    datas=[('src/core', 'core'), ('input', 'input'), ('output', 'output')],
    hiddenimports=['moviepy', 'imageio', 'imageio_ffmpeg', 'numpy', 'PIL', 'cv2', 'pydub'],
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
    name='视频剪辑工具',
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
