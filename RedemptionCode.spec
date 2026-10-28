# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

project_root = Path(SPECPATH)

a = Analysis(
    [str(project_root / 'RedemptionCode.py')],
    pathex=[str(project_root)],
    binaries=[],
    datas=[
        (str(project_root / 'assets/redemption_code/Coupon.png'), 'assets/redemption_code'),
        (str(project_root / 'assets/redemption_code/CouponConfirm.png'), 'assets/redemption_code'),
        (str(project_root / 'assets/redemption_code/RedemptionSuccessful.png'), 'assets/redemption_code'),
        (str(project_root / 'assets/redemption_code/RedemptionFailed.png'), 'assets/redemption_code'),
        (str(project_root / 'assets/redemption_code/RedemptionConfirm.png'), 'assets/redemption_code'),
    ],
    hiddenimports=[],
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
    name='RedemptionCode',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
