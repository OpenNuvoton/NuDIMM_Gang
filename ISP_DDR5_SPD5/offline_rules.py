"""Pure validation helpers for offline (Data Flash) programming.

Data Flash layout, base = CONFIG1 of the control board:
    base + 0x000 : SPD, 1024 bytes
    base + 0x400 : [bin length u32 LE][bin crc32 u32 LE][bin ...]

APROM and SPD are both optional (at least one is required). A part that is not
programmed is left blank (0xFF), which the firmware treats as "not present".
"""
import os
import zlib

APROM_SIZE = 0x10000
APROM_MAGIC_OFFSET = 0xFFF0
APROM_MAGICS = {
    0x032000E0: 'NUC1264',
    0x49445053: 'NUC1263',
}

SPD_SIZE = 1024
DF_SPD_OFFSET = 0x0
DF_BIN_OFFSET = 0x400
DF_BIN_HEADER_SIZE = 8


def df_required_size(aprom_len):
    return DF_BIN_OFFSET + DF_BIN_HEADER_SIZE + aprom_len


def crc32_of(data):
    return zlib.crc32(bytes(data)) & 0xFFFFFFFF


def check_aprom(data):
    """Return (ok, message, chip_type)."""
    if len(data) != APROM_SIZE:
        return False, 'APROM file must be exactly 0x%X bytes (got 0x%X)!' % (APROM_SIZE, len(data)), None
    magic = int.from_bytes(bytes(data[APROM_MAGIC_OFFSET:APROM_MAGIC_OFFSET + 4]), 'little')
    chip = APROM_MAGICS.get(magic)
    if chip is None:
        return False, ('APROM magic number at 0x%X is not a valid NUC1263/NUC1264 image!'
                       % APROM_MAGIC_OFFSET), None
    return True, '', chip


def load_aprom(path):
    """Return (ok, message, data, chip_type)."""
    if not path:
        return False, 'Please select APROM file!', [], None
    if not os.path.isfile(path):
        return False, 'APROM file does not exist!', [], None
    if os.path.splitext(path)[1].lower() != '.bin':
        return False, 'APROM file must be a .bin file!', [], None
    try:
        with open(path, 'rb') as f:
            data = list(f.read())
    except OSError as e:
        return False, 'Cannot read APROM file: %s' % e, [], None
    ok, msg, chip = check_aprom(data)
    if not ok:
        return False, msg, [], None
    return True, '', data, chip


def parse_spd_text(text):
    """Strict SPD text parser: exactly 1024 hex tokens, each 0x00..0xFF.
    Return (ok, message, values)."""
    tokens = text.split()
    if len(tokens) != SPD_SIZE:
        return False, 'SPD file must contain exactly %d bytes (got %d)!' % (SPD_SIZE, len(tokens)), []
    values = []
    for i, tok in enumerate(tokens):
        if len(tok) > 2:
            return False, 'SPD byte %d ("%s") is not a 1-byte hex value!' % (i, tok), []
        try:
            values.append(int(tok, 16))
        except ValueError:
            return False, 'SPD byte %d ("%s") is not a valid hex value!' % (i, tok), []
    return True, '', values


def load_spd(path):
    """Return (ok, message, values)."""
    if not path:
        return False, 'Please select SPD file!', []
    if not os.path.isfile(path):
        return False, 'SPD file does not exist!', []
    if os.path.splitext(path)[1].lower() != '.spd':
        return False, 'SPD file must be a .spd file!', []
    try:
        with open(path, 'r') as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        return False, 'Cannot read SPD file: %s' % e, []
    return parse_spd_text(text)


def check_dataflash(config0, config1, nvm_size, aprom_len=APROM_SIZE):
    """Validate the control board Data Flash. Return (ok, message, base)."""
    if config0 & 0x1:
        return False, 'Data Flash is disabled on the control board (CONFIG0 bit0 = 1)!', 0
    if config1 in (0, 0xFFFFFFFF):
        return False, 'Data Flash base address (CONFIG1) is not configured!', 0
    need = df_required_size(aprom_len) if aprom_len else DF_SPD_OFFSET + SPD_SIZE
    if nvm_size < need:
        return False, ('Data Flash is too small: 0x%X bytes available, 0x%X required!'
                       % (nvm_size, need)), 0
    return True, '', config1
