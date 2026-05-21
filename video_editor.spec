# -*- mode: python ; coding: utf-8 -*-

import sys
import os

block_cipher = None

spec_path = os.path.abspath(sys.argv[0])
project_root = os.path.dirname(spec_path)

try:
    import imageio
    imageio_path = os.path.dirname(imageio.__file__)
except:
    imageio_path = ''

a = Analysis(
    [os.path.join(project_root, 'src', 'gui.py')],
    pathex=[project_root, os.path.join(project_root, 'src')],
    binaries=[],
    datas=[
        (os.path.join(project_root, 'src', 'core'), 'core'),
        (os.path.join(project_root, 'input'), 'input'),
        (os.path.join(project_root, 'output'), 'output'),
    ],
    hiddenimports=[
        'moviepy',
        'moviepy.video',
        'moviepy.audio',
        'moviepy.video.io.VideoFileClip',
        'moviepy.video.compositing.CompositeVideoClip',
        'moviepy.video.compositing.concatenate',
        'moviepy.audio.io.AudioFileClip',
        'moviepy.audio.compositing.CompositeAudioClip',
        'moviepy.video.VideoClip',
        'moviepy.audio.AudioClip',
        'moviepy.video.fx.all',
        'moviepy.audio.fx.all',
        'numpy',
        'PIL',
        'PIL.Image',
        'cv2',
        'pydub',
        'imageio',
        'imageio.plugins.ffmpeg',
        'imageio_ffmpeg',
        'decorator',
        'tqdm',
        'proglog',
        'imageio.plugins',
        'imageio.plugins.pyav',
        'imageio.plugins.pillow',
        'imageio.plugins.ffmpeg',
    ],
    hookspath=[],
    hooksconfig={},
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
    name='视频剪辑工具',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='视频剪辑工具',
)
