# PyInstaller build recipe. Run on Windows x64, not on Linux/macOS.
from PyInstaller.utils.hooks import collect_all

packages = [
    "torch", "torchaudio", "speechbrain", "hyperpyyaml", "faster_whisper",
    "ctranslate2", "onnxruntime", "piper", "sounddevice", "soundfile",
    "pycaw", "comtypes", "numpy", "scipy", "psutil", "requests",
]
datas, binaries, hiddenimports = [], [], []
for package in packages:
    try:
        pkg_datas, pkg_bins, pkg_hidden = collect_all(package)
        datas += pkg_datas
        binaries += pkg_bins
        hiddenimports += pkg_hidden
    except Exception:
        # Some optional package namespaces differ slightly between releases.
        pass

hiddenimports += [
    "torch._C", "torchaudio", "speechbrain.inference.speaker", "hyperpyyaml", "piper.download_voices",
    "piper.voice", "sounddevice", "_sounddevice_data", "comtypes.stream",
]

a = Analysis(
    ["src/main.py"],
    pathex=["src"],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["pytest", "IPython", "notebook", "jupyter", "tkinter.test"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="AtlasAssistant",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="AtlasAssistant",
)
