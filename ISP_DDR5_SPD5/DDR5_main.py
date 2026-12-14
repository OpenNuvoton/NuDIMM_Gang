import ctypes
import math
import os
import serial
import sys 
import struct

import time
import threading
import functools
import hid

from ctypes import *
import configparser
from configparser import ConfigParser
from datetime import datetime, timedelta
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import QDate, QThread, QObject, QRegularExpression, Qt, Signal, Slot, QSize
from PySide6.QtWidgets import QMainWindow, QStyledItemDelegate, QLineEdit, QSizePolicy, QMessageBox as _BaseMessageBox
from PySide6.QtGui import QActionGroup, QRegularExpressionValidator, QTextCursor, QIcon, QColor, QBrush, QPixmap
from webbrowser import open_new

from DDR5_mainwindow_tab_new_2 import Ui_MainWindow
from list_table import dimm_type, pmic, ts5, module_speed
#from DDR_config_spd_simple import Dialog_Ui_3
from DDR_spd_detail import Dialog_Spd_Detail
from DDR_offline import Dialog_Offline
import offline_rules
from FlashInfo import *
from PartNumID import *

def _resolve_dialog_parent(parent):
    if parent is not None:
        return parent
    app = QtWidgets.QApplication.instance()
    if app is None:
        return None
    active = app.activeWindow()
    if active is not None:
        return active
    for widget in app.topLevelWidgets():
        if isinstance(widget, QMainWindow):
            return widget
    return None

def get_first_day_of_week(year, week_number):
    # ISO 8601 week date system: Week 1 is the week with the first Thursday of the year
    # January 4th is always in week 1.
    fourth_jan = datetime(year, 1, 4)
    delta_days = timedelta(days=(week_number-1)*7 - fourth_jan.weekday())
    first_day_of_week = fourth_jan + delta_days
    return QDate(first_day_of_week.year, first_day_of_week.month, first_day_of_week.day)

def qdate_to_year_week(qdate):
    # Convert QDate to datetime.date
    date_py = datetime(qdate.year(), qdate.month(), qdate.day())
    # Get ISO year, week number, and weekday
    
    iso_year, iso_week, _ = date_py.isocalendar()
    return iso_year, iso_week 
    
class QMessageBox(_BaseMessageBox):
    @classmethod
    def _show(cls, icon, parent, title, text):
        owner = _resolve_dialog_parent(parent)
        box = _BaseMessageBox(icon, str(title), str(text),
                              _BaseMessageBox.StandardButton.Ok, owner)
        box.setWindowTitle(str(title))
        box.setWindowFlag(QtCore.Qt.WindowType.WindowMinimizeButtonHint, False)
        box.setWindowFlag(QtCore.Qt.WindowType.WindowMaximizeButtonHint, False)
        box.setWindowFlag(QtCore.Qt.WindowType.WindowContextHelpButtonHint, False)
        _lay = box.layout()
        if _lay is not None:
            _lay.addItem(
                QtWidgets.QSpacerItem(240, 0,
                    QtWidgets.QSizePolicy.Policy.Minimum,
                    QtWidgets.QSizePolicy.Policy.Expanding),
                _lay.rowCount(), 0, 1, _lay.columnCount())
        return box.exec()

    @classmethod
    def warning(cls, parent, title, text, *args, **kwargs):
        return cls._show(_BaseMessageBox.Icon.Warning, parent, title, text)

    @classmethod
    def information(cls, parent, title, text, *args, **kwargs):
        return cls._show(_BaseMessageBox.Icon.Information, parent, title, text)


VOIDFUNCTYPE = CFUNCTYPE(c_void_p)
UINTFUNCTYPE = CFUNCTYPE(c_uint)
RWFUNCTYPE = CFUNCTYPE(c_uint, c_uint, POINTER(c_ubyte))

APP_MODE = False

version_number_major = "2"
version_number_minor = "0"
pack_size = 1024
pause_time = 0.015
reg_pause_time = 0.006

APROM_MAGIC_OFFSET = 0xFFF0
APROM_MAGIC_NUC1264 = 0x032000E0
APROM_MAGIC_NUC1263 = 0x49445053

# I2C connect clock, indexed by the "I2C Clock" combo box (comboBox). The clock is
# volatile on the control board (not stored in Flash) and defaults to 400 kHz.
I2C_CLOCK_TABLE = [100000, 200000, 400000]
# First control board firmware that applies the clock without storing it in Flash
# and supports the offline I2C CLOCK menu.
FW_VER_VOLATILE_CLOCK = 0x1B

# Setting file (.cfg) format version written by Save Setting.
SETTING_VERSION = 2

# Per-slot boot state reported by Get_Boot (CMD_GET_HUBBOOT). Keep in sync with
# the firmware (isp_user.c):
#   0x0 = APROM, 0x1 = LDROM   -> Nuvoton ISP device present (APROM programmable)
#   BOOT_HUB_ONLY = 0x2        -> only an SPD5 hub (Nuvoton or 3rd-party);
#                                 SPD read/write allowed, APROM programming not.
BOOT_APROM = 0x0
BOOT_LDROM = 0x1
BOOT_HUB_ONLY = 0x2

class DEV_IO(Structure):
    _fields_ = [
        ("init",CFUNCTYPE(c_void_p)),                           # be called at init state
        ("open",CFUNCTYPE(c_uint)),                             # return True or False
        ("close",CFUNCTYPE(c_void_p)),                          # no return 
        ("write",CFUNCTYPE(c_uint, c_uint, POINTER(c_ubyte))),  # return 1 when success, 0 when fail
        ("read",CFUNCTYPE(c_uint, c_uint, POINTER(c_ubyte))),   # return read value length
    ]
                
class io_handle_t(Structure):
    _fields_ = [
        ("dev_open", c_uint),
        ("bResendFlag", c_uint),
        ("m_usCheckSum",c_ubyte),
        ("ac_buffer",c_ubyte * (pack_size + 1)),
        ("dev_io",POINTER(c_void_p)),
        ("m_dev_io",DEV_IO),
    ]


class USB_dev_io:

    dev = None
    def _init_(self):
        self.dev = None
    
    def USB_init(self):
        self.dev = hid.device()
    
    def USB_open(self):
        test = 0;
        if self.dev == None:
            self.dev = hid.device()
            
        try:
            self.dev.open(0x0416, 0x5020)
        except Exception as e:
            test = 1
            try:
                self.dev.close()
            except Exception:
                pass
            self.dev = None
            
        if (test > 0):
            print('USB not found')
            return False
        else: 
            print('Get USB information')
            return True
    
    def USB_close(self):
        try:
            if self.dev != None:
                self.dev.close()
            self.dev = None
            print('Close USB Connection')
            
        except Exception as e:
            print(f"Exception occurred: {e}")
            import traceback
            traceback.print_exc()
            
    def USB_write(self, Ctime, buffer):
        try:
            data = (c_ubyte * (pack_size + 1)).from_address(ctypes.addressof(buffer.contents))
            bytes_data = bytearray(data)
            bytes_written = self.dev.write(bytes_data)
            if bytes_written >= len(bytes_data):
                return 1
            else:
                return 0
                
        except Exception as e:
            print(f"Exception occurred: {e}")
            import traceback
            traceback.print_exc()
            return 0
        
    def USB_read(self, Ctime, buffer):
        try:
            if self.dev is None:
                return 0
            # C++ DEV_IO timeout arguments are milliseconds; cap defensive outliers.
            timeout_ms = min(max(int(Ctime), 1), 60000)
            return_str = self.dev.read((pack_size + 1), timeout_ms) #return by string
            
            buffer_as_bytes = (c_ubyte * (len(return_str)+1))()
            buffer_as_bytes[1:] = return_str
            memmove(buffer, buffer_as_bytes, len(buffer_as_bytes))
            return len(buffer_as_bytes) - 1
            
        except Exception as e:
            print(f"Exception occurred: {e}")
            import traceback
            traceback.print_exc()
            return 0


class BoardBusy(Exception):
    """Raised on the GUI thread when another thread is holding the USB transaction lock."""


class _LockedFunc:
    """Callable wrapper of one DLL function; .restype/.argtypes are forwarded to the real function."""
    __slots__ = ('_func', '_name', '_owner')

    def __init__(self, func, name, owner):
        object.__setattr__(self, '_func', func)
        object.__setattr__(self, '_name', name)
        object.__setattr__(self, '_owner', owner)

    def __call__(self, *args, **kwargs):
        return self._owner.call(self._name, self._func, *args, **kwargs)

    def __getattr__(self, name):
        return getattr(self._func, name)

    def __setattr__(self, name, value):
        setattr(self._func, name, value)


class LockedLib:
    """Serializes every DLL call (one USB transaction at a time)."""
    GUI_LOCK_TIMEOUT = 1.0

    def __init__(self, lib):
        self._lib = lib
        self._lock = threading.RLock()

    def __getattr__(self, name):
        return _LockedFunc(getattr(self._lib, name), name, self)

    def call(self, name, func, *args, **kwargs):
        if threading.current_thread() is threading.main_thread():
            # never block the GUI thread behind a long worker transaction
            if not self._lock.acquire(timeout=self.GUI_LOCK_TIMEOUT):
                raise BoardBusy()
        else:
            self._lock.acquire()
        try:
            return func(*args, **kwargs)
        finally:
            self._lock.release()


def usb_action(func):
    """Decorator for GUI-thread entry points that talk to the board: ignore the call while a worker is
    running or another action is in progress, and drop clicks queued while the GUI thread was blocked."""
    @functools.wraps(func)
    def wrapper(self, *args):
        if self.is_working or self._usb_action_busy or self._cooldown:
            return
        if self.reconnect_required and func.__name__ != 'Ui_open':
            return
        self._usb_action_busy = True
        try:
            return func(self)
        except BoardBusy:
            return
        finally:
            self._usb_action_busy = False
    return wrapper


def worker_task(func):
    """End the thread exactly once, even when a task catches or raises an exception."""
    @functools.wraps(func)
    def wrapper(self):
        try:
            return func(self)
        except Exception as exc:
            self.error.emit(str(exc))
        finally:
            self.exited.emit()
    return wrapper


class Worker(QObject):
    finished = Signal()
    exited = Signal()
    error = Signal(str)
    update_progress_signal = Signal(int, str) 
    update_table_signal = Signal(int, int)
    change_table_signal = Signal()
    end_signal = Signal()
    scan_done_signal = Signal(object)
    slot_refresh_signal = Signal(object)
    clock = 400000    # I2C clock (Hz) applied by connect_scan; set by the GUI before the worker starts
    
    def __init__(self, ui):
        super().__init__()
        self.ui = ui
        self.clock = ui.active_i2c_clock

    def read_stable_boot(self, bsel=0x0F, bext=0x01, attempts=4, stable_samples=2):
        return self.ui.get_stable_boot(bsel, bext, attempts, stable_samples)

    # ---- Connect + SLOT scan (runs in the worker thread, never in the GUI thread) ----

    def begin_usb_session(self):
        # ext=0xA5 marks an explicit Connect, never an in-burn ISP_Connect heartbeat.
        # Older firmware ignores ext on CMD_CONNECT and still returns its device ID.
        ui = self.ui
        device_id = c_uint(0)
        if not ui.lib.ISP_Write(pointer(ui.io_handle_t), 0xAE, 0xA5, None, 0, 2000):
            return False
        ret = ui.lib.ISP_Read(pointer(ui.io_handle_t), byref(device_id), 4, 2000, None, None)
        return bool(ret and not ui.io_handle_t.bResendFlag)

    @Slot()
    @worker_task
    def connect_scan(self):
        try:
            if self.ui.reconnect_required:
                # Only explicit Connect starts a fresh session; never reopen during a burn.
                self.ui.lib.ISP_Close(byref(self.ui.io_handle_t))
            opened = False
            for attempt in range(20):
                if self.ui.lib.ISP_Open(byref(self.ui.io_handle_t)):
                    opened = True
                    break
                if attempt < 19:
                    time.sleep(0.5)
            if not opened:
                res = {'ok': False, 'reason': 'connect'}
            else:
                time.sleep(0.3)
                if self.begin_usb_session():
                    res = self.scan_board()
                else:
                    res = {'ok': False, 'reason': 'session'}
        except Exception as e:
            print(f"An exception occurred in connect_scan: {e}")
            import traceback
            traceback.print_exc()
            res = {'ok': False, 'reason': 'exception'}
        if not res.get('ok'):
            # Close the HID handle here: closing a handle of a stalled board can block, and the GUI
            # thread must not be the one waiting for it.
            self.ui.lib.ISP_Close(byref(self.ui.io_handle_t))
        self.scan_done_signal.emit(res)
        self.finished.emit()

    def scan_board(self):
        ui = self.ui
        h = ui.io_handle_t
        res = {'ok': False, 'reason': '', 'slots': {}, 'a_state': 0, 'h_state': 0}

        connected = False
        for attempt in range(1, 21):
            h.m_uCmdIndex = 1
            if ui.lib.ISP_Connect(byref(h), 2000):
                connected = True
                break
            print(f"--- Try to Connect to Control Board --- Try Count: {attempt} ---")
            time.sleep(0.2)
        if not connected:
            res['reason'] = 'connect'
            return res

        ui.m_ucFW_VER = 0
        for _ in range(10):
            h.bResendFlag = False
            fw_ver = ui.lib.ISP_GetVersion(byref(h))
            if fw_ver != 0 and not h.bResendFlag:
                ui.m_ucFW_VER = fw_ver
                break
            time.sleep(0.25)
        if ui.m_ucFW_VER == 0:
            res['reason'] = 'board_not_ready'
            return res
        print("Get Control Board Firmware Version")
        ui.m_ulDeviceID = ui.lib.ISP_GetDeviceID(byref(h))
        if h.bResendFlag or ui.m_ulDeviceID == 0:
            res['reason'] = 'device_id'
            return res
        print("Get Control Board Nuvoton UID")
        if not ui.lib.ISP_Read_Config(byref(h), ui.config) or h.bResendFlag:
            res['reason'] = 'config'
            return res
        ui.update_flash()
        print("Get Control Board Nuvoton Config")
        res['fw_ver'] = ui.m_ucFW_VER

        clock = self.clock
        ret = ui.lib.ISP_SetClock(pointer(h), clock)
        if not ret:
            print("--- Set I2C Clock %d Hz Fail ---" % clock)
            res['reason'] = 'clock'
            return res
        else:
            print("--- I2C Clock: %d kHz ---" % (clock // 1000))

        bsel = 0xF
        bext = 0x1
        snapshot = self.read_stable_boot(bsel, bext, attempts=4, stable_samples=2)
        if snapshot is None:
            res['reason'] = 'boot_scan'
            return res
        boot = snapshot['boot']
        num2 = snapshot['num']
        num2_ext = snapshot['num_ext']

        def read_reg(vsel, vext, reg):
            NumID = c_ubyte(0)
            NumID_ext = c_ubyte(0)
            value = ui.lib.Read_Reg(pointer(h), vsel, vext, reg, byref(NumID), byref(NumID_ext)) & 0xFFFFFFFFFF
            if h.bResendFlag:
                raise RuntimeError('SLOT metadata scan stopped: USB reply failed; reconnect before retrying')
            present = bool((NumID.value & vsel) or (NumID_ext.value & vext))
            return value, present and not h.bResendFlag

        slot_sum = 0
        hub_sum = 0
        for i in range(1, 6):
            if (i != 5):
                vsel = 0x1 << (i - 1)
                vext = 0
            else:
                vsel = 0
                vext = 1
            slot = {'kind': 'NONE'}
            if ((num2 & bsel) and (bsel & vsel)) or ((num2_ext & bext) and (bext & vext)):
                boot_byte = (boot >> (8 * (i - 1))) & 0xFF
                if boot_byte == BOOT_LDROM:
                    slot['kind'] = 'LDROM'
                    slot_sum += 0x1 << (i - 1)
                    hub_sum += 0x1 << (i - 1)
                elif boot_byte == BOOT_APROM:
                    slot['kind'] = 'APROM'
                    slot_sum += 0x1 << (i - 1)
                    hub_sum += 0x1 << (i - 1)
                elif boot_byte == BOOT_HUB_ONLY:
                    # SPD5 hub present but no Nuvoton ISP device: SPD only.
                    slot['kind'] = 'HUB'
                    hub_sum += 0x1 << (i - 1)

                if slot['kind'] == 'LDROM':
                    Num = c_ubyte(0)
                    Num_ext = c_ubyte(0)
                    version = ui.lib.Get_Version(pointer(h), vsel, vext, byref(Num), byref(Num_ext)) & 0xFFFFFFFFFF
                    if h.bResendFlag:
                        raise RuntimeError('SLOT version scan stopped: USB reply failed')
                    slot['ver'] = hex((version >> (8 * (i - 1))) & 0xFF)
                    build = ui.lib.Get_FWBuild(pointer(h), vsel, vext, byref(Num), byref(Num_ext)) & 0xFFFFFFFF
                    if h.bResendFlag:
                        raise RuntimeError('SLOT build scan stopped: USB reply failed')
                    slot['build'] = "0x%08X" % build
                elif slot['kind'] == 'APROM':
                    FW, present = read_reg(vsel, vext, 2)
                    slot['fw'] = hex((FW >> (8 * (i - 1))) & 0xFF) if present else None
                    ID, present = read_reg(vsel, vext, 21)
                    slot['cid'] = hex((ID >> (8 * (i - 1))) & 0xFF) if present else None
            res['slots'][i] = slot

        res['a_state'] = slot_sum
        res['h_state'] = hub_sum
        res['ok'] = True
        return res

    def drain_input(self):
        # Drop replies that arrived late (after a read timeout) so they are not taken as the answer
        # of the next command. Only used by link_sync, never inside the normal read/write path.
        ui = self.ui
        dev = ui.USB_dev_io.dev
        if dev is None:
            return
        with ui.lib._lock:
            for _ in range(64):
                try:
                    if not dev.read(pack_size + 1, 30):
                        break
                except Exception:
                    break

    def link_sync(self, tries=5):
        # Ping the control board until the reply to a GetVersion request is the matching one.
        # A timeout or a checksum mismatch means the firmware was still busy or an old reply was
        # queued: drain the input queue and ask again.
        ui = self.ui
        h = ui.io_handle_t
        for _ in range(tries):
            if not h.dev_open:
                return False
            ver = ui.lib.ISP_GetVersion(byref(h))
            if ver != 0 and ver == ui.m_ucFW_VER and not h.bResendFlag:
                return True
            self.drain_input()
            time.sleep(0.2)
        return False

    @Slot()    
    @worker_task
    def write_aprom_online(self):
        try:
            self.ui.APROM_file = []
            self.ui.read_APROM_file()
            lenAPROM = self.ui.APROM_size
            start_addr = 0x0
            bsel, bext = self.ui.board_select_2()

            self.update_progress_signal.emit(0, "Preparing")
            if not (bsel or bext):
                self.error.emit('Select at least one SLOT for APROM programming.')
                self.finished.emit()
                return
            snapshot = self.read_stable_boot(bsel, bext, attempts=4, stable_samples=2)
            if snapshot is None:
                self.error.emit('Could not obtain a stable SLOT boot-state scan; APROM was not erased.')
                self.finished.emit()
                return
            for i, state in enumerate(snapshot['states']):
                selected = bool((bsel & (1 << i)) if i < 4 else (bext & 0x01))
                if selected and state != BOOT_LDROM:
                    self.error.emit(f'SLOT {i + 1 if i < 4 else 0} is not confirmed in LDROM; APROM was not erased.')
                    self.finished.emit()
                    return
            
            is_1264 = (self.ui.aprom_magic_type() == 'NUC1264')
            page_size = 512 if is_1264 else 2048
            erase_chip_type = 1 if is_1264 else 0
            print(f'page_size = {page_size}')
            pcount = math.ceil(lenAPROM / page_size) 
            
            print("--- Try to Erase APROM ---")   
            if not self.ui.lib.Erase_APROM(pointer(self.ui.io_handle_t), bsel, bext, pcount, start_addr, erase_chip_type):
                self.error.emit('APROM erase command timed out or returned an invalid response.')
                self.finished.emit()
                return
            time.sleep(1)
            print("--- Erase APROM Command Done ---")

            print("--- Try to Write APROM ---")
            self.ui.APROM_file_ctypes = (ctypes.c_ubyte * lenAPROM)(*self.ui.APROM_file)
            array_pointer = ctypes.pointer(self.ui.APROM_file_ctypes)
            #b_second = time.time()
            i = 0
            c_state = True
            self.update_progress_signal.emit(0, "Writing")
            while i < lenAPROM:
                if not self.ui.check_connect_board():
                    raise RuntimeError('APROM programming stopped: USB connection check failed; reconnect before retrying')
                buffer = ctypes.cast(ctypes.addressof(array_pointer.contents) + i, POINTER(c_ubyte))
                dcount = min(pack_size - 12, lenAPROM - i, page_size - 12)
                ret = self.ui.lib.Write_APROM(byref(self.ui.io_handle_t), bsel, bext, dcount, start_addr + i, buffer)
                if not ret or self.ui.io_handle_t.bResendFlag:
                    self.error.emit(f'APROM write failed or timed out at address 0x{start_addr + i:08X}.')
                    self.finished.emit()
                    return
                i += dcount
                self.update_progress_signal.emit(int(i * 100 / lenAPROM), "Writing")

            if not c_state:
                self.update_progress_signal.emit(0, "Writing")
                print("--- Write APROM Interrupted ---")
                self.finished.emit()
                return
                
            print("--- Write APROM Done ---")
            
            print("--- Try to Verify APROM ---")
            self.ui.verify = [True, True, True, True, True]
            self.update_progress_signal.emit(0, "Verifying")
            i = 0
            c_state = True
            b_second = time.time()
            if not self.ui.check_connect_board():
                raise RuntimeError('APROM Verify stopped: USB connection check failed; no Verify sent; reconnect before retrying')
                
            NumID = c_ubyte(0)
            NumID_ext = c_ubyte(0)    

            ret = self.ui.lib.Verify_APROM_Checksum(byref(self.ui.io_handle_t), bsel, bext, self.ui.APROM_crc32_Checksum)
            if self.ui.io_handle_t.bResendFlag:
                raise RuntimeError('APROM Verify stopped: USB send/reply failed; slots were not rebooted; reconnect before retrying')
            
            if not c_state:
                self.update_progress_signal.emit(0, "Writing")
                print("--- Verify APROM Interrupted ---")
                self.finished.emit()
                return
                
            self.ui.verify_file(ret)
            print("--- Verify APROM Done ---")
            f_second = time.time()
            print("Verify APROM: " + str(f_second - b_second) + " seconds cost.")
            
            vstr = "Idle"
            if (bext & 0x1):
                vstr = "Success" if self.ui.verify[4] == True else "Fail"
            print("Verify SLOT " + str(0) + ": " + vstr)
            
            for p in range(0, 4): 
                vstr = "Idle"
                if (bsel & (0x1 << p)):
                    vstr = "Success" if self.ui.verify[p] == True else "Fail"
                print("Verify SLOT " + str(p + 1) + ": " + vstr)               

            verify_failed = ((bext & 0x1) and not self.ui.verify[4]) or any(
                (bsel & (1 << p)) and not self.ui.verify[p] for p in range(4)
            )
            if verify_failed:
                self.error.emit('APROM checksum verification failed or timed out; the slots were not rebooted.')
                self.finished.emit()
                return
            
            self.update_progress_signal.emit(0, "Waiting for SLOT reboot")
            print("--- Try to Jump Code ---")
            if self.ui.jump_and_wait(bsel, bext, 0x0):
                print("--- Jump Code Done ---")
                scan = self.scan_board()
                scan['selected_mask'] = bsel | (bext << 4)
                self.slot_refresh_signal.emit(scan)
                if not scan.get('ok'):
                    self.error.emit('Programming completed, but SLOT status could not be refreshed. Please reconnect and verify the slots.')
                    self.finished.emit()
                    return
                self.update_progress_signal.emit(100, "Idle")
                self.end_signal.emit()
                self.finished.emit()
            else:
                print("--- Jump Code Failed ---")
                self.error.emit('SLOT did not return to APROM in time. Please check the SLOT status.')
                self.finished.emit()

        except Exception as e:
            print(f"An exception occurred: {e}")
            self.error.emit(str(e))          
            
    def _offline_write_region(self, addr, payload, done, total):
        """Write payload to Data Flash. Returns (status, done); status is
        'ok', 'fail' or 'lost' (connection lost)."""
        ui = self.ui
        chunk = pack_size - 12
        pos = 0
        while pos < len(payload):
            if not ui.check_connect_board():
                return 'lost', done
            n = min(chunk, len(payload) - pos)
            buf = (c_ubyte * n).from_buffer_copy(payload[pos:pos + n])
            if not ui.lib.ISP_Update_DataFlash(byref(ui.io_handle_t), n, addr + pos, byref(buf)):
                return 'fail', done
            pos += n
            done += n
            self.update_progress_signal.emit(min(100, done * 100 // total), "Writing")
        return 'ok', done

    @Slot()
    @worker_task
    def write_aprom_offline(self):
        ui = self.ui
        ui.offline_result = (False, 'Offline programming failed.')
        try:
            if not self.link_sync():
                ui.offline_result = (False, 'Control board is not ready. Please reconnect and try again.')
                self.finished.emit()
                return
            aprom = bytes(self.offline_aprom)
            spd = bytes(self.offline_spd)

            ok, msg, base = offline_rules.check_dataflash(ui.config[0], ui.config[1], ui.nvm_size, len(aprom))
            if not ok:
                ui.offline_result = (False, msg)
                self.finished.emit()
                return

            # Data Flash layout: base+0x0 SPD(1024) / base+0x400 [len][crc32][bin]
            # APROM and SPD are each optional; a part that is not given stays blank (0xFF)
            # after the erase, which the firmware reads as "No Bin / No SPD in Flash".
            header = len(aprom).to_bytes(4, 'little') + offline_rules.crc32_of(aprom).to_bytes(4, 'little')
            image = header + aprom if aprom else b''
            total = len(spd) + len(image)
            # Write order: SPD, bin body, header LAST. The firmware treats a blank header
            # (0xFFFFFFFF) as "No Bin in Flash", so an interrupted write can never look valid.
            write_plan = []
            if spd:
                write_plan.append((base + offline_rules.DF_SPD_OFFSET, spd))
            if aprom:
                write_plan.append((base + offline_rules.DF_BIN_OFFSET + offline_rules.DF_BIN_HEADER_SIZE, aprom))
                write_plan.append((base + offline_rules.DF_BIN_OFFSET, header))

            print("--- Try to Erase Offline Data Flash ---")
            ui.lib.ISP_Erase_DataFlash(byref(ui.io_handle_t))
            time.sleep(1)

            print("--- Try to Write Offline Data ---")
            self.update_progress_signal.emit(0, "Writing")
            done = 0
            for addr, payload in write_plan:
                status, done = self._offline_write_region(addr, payload, done, total)
                if status == 'lost':
                    print("--- Write Offline Interrupted ---")
                    self.update_progress_signal.emit(0, "Writing")
                    ui.offline_result = (False, 'Control board connection lost. Offline data is incomplete!')
                    self.finished.emit()
                    return
                if status == 'fail':
                    print("--- Write Offline Fail ---")
                    ui.offline_result = (False, 'Writing Data Flash failed. Offline data is incomplete!')
                    self.finished.emit()
                    return
            print("--- Write Offline Done ---")

            print("--- Try to Verify Offline Data ---")
            read_chunk = 32
            # (offset, expected bytes). A part that was not written must read back blank,
            # otherwise the firmware could mistake stale data for a valid image.
            segments = [
                (offline_rules.DF_SPD_OFFSET, spd if spd else b'\xff' * read_chunk),
                (offline_rules.DF_BIN_OFFSET, image if aprom else b'\xff' * offline_rules.DF_BIN_HEADER_SIZE),
            ]
            verify_total = sum(len(seg) for _, seg in segments)
            self.update_progress_signal.emit(0, "Verifying")
            verified = 0
            for seg_off, seg in segments:
                pos = 0
                while pos < len(seg):
                    if not ui.check_connect_board():
                        ui.offline_result = (False, 'Control board connection lost during verify!')
                        self.finished.emit()
                        return
                    n = min(read_chunk, len(seg) - pos)
                    data = (c_ubyte * n)()
                    got = ui.lib.ISP_Read_DataFlash(byref(ui.io_handle_t), n, base + seg_off + pos, byref(data))
                    if not got:
                        ui.offline_result = (False, 'Read back failed at Data Flash offset 0x%X!' % (seg_off + pos))
                        self.finished.emit()
                        return
                    if bytes(data) != seg[pos:pos + n]:
                        print("--- Verify Offline Fail at offset 0x%X ---" % (seg_off + pos))
                        ui.offline_result = (False, 'Verify failed at Data Flash offset 0x%X!' % (seg_off + pos))
                        self.finished.emit()
                        return
                    pos += n
                    verified += n
                    self.update_progress_signal.emit(min(100, verified * 100 // verify_total), "Verifying")
            print("--- Verify Offline Done ---")

            ui.offline_result = (True, 'Offline data written and verified.')
            self.finished.emit()

        except Exception as e:
            print(f"An exception occurred: {e}")
            self.error.emit(str(e))

    @Slot()
    @worker_task
    def read_spd(self):
        print(f"Starting read_spd for bsel={self.ui.board_select_solo()}") #Debug Feature
        try:
            bsel = int(self.ui.board_select_solo() & 0xF) 
            bext = 1 if (self.ui.board_select_solo() == 0x10) else 0
            i = self.ui.reverse_single(bsel, bext)
            Num = c_ubyte(0)
            Num_ext = c_ubyte(0)
            boot = self.ui.get_boot(bsel, bext, Num, Num_ext)
            
            if (((boot >> (8 * (i))) & 0xFF) == 0x1):  #"LDROM"
                self.ui.lib.Jump_Code(pointer(self.ui.io_handle_t), bsel, bext, 0x0)
                time.sleep(1)

            print(f"--- Read SPD Start ---")
            for h in range(0, 8):
                for i in range(0, 4):
                    data = (c_ubyte * 32)()
                    ret = self.ui.lib.Read_Info32(pointer(self.ui.io_handle_t), bsel, bext, h, i, byref(data), byref(Num), byref(Num_ext))
                    if not ret or self.ui.io_handle_t.bResendFlag:
                        raise RuntimeError('SPD read stopped at page %d offset 0x%02X: USB send/reply failed; reconnect before retrying' % (h, i * 32))
                    
                    if (Num.value != bsel):
                        for ri in range(0, 4):
                            if bsel & (0x1 << ri) != 0 and Num.value & (0x1 << ri) == 0:
                                print(f'slot {ri + 1} page {h} is blocked by write protect')
                        
                    if (Num_ext.value != bext):
                        if bext != 0 and Num_ext.value == 0:
                            print(f'slot {0} page {h} is blocked by write protect')
                    
                    index = h * 128 + i * 32
                    for j in range(0, 32):
                        self.update_table_signal.emit(index + j, data[j])

            self.Reset_SPD_page(bsel, bext)
            print("--- Read SPD Finish ---")
            self.change_table_signal.emit()
                
            self.finished.emit()

        except Exception as e:
            print(f"An exception occurred in read_spd: {e}")
            import traceback
            traceback.print_exc()
            self.error.emit(str(e))
           
    def Reset_SPD_page(self, bsel, bext):
        Num = c_ubyte(0)
        Num_ext = c_ubyte(0)
        ret = self.ui.lib.Write_Reg(pointer(self.ui.io_handle_t), bsel, bext, 11, 0, byref(Num), byref(Num_ext))
        if not ret or self.ui.io_handle_t.bResendFlag:
            raise RuntimeError('SPD page reset stopped: USB send/reply failed; reconnect before retrying')
        if (Num.value & bsel) != bsel or (Num_ext.value & bext) != bext:
            raise RuntimeError('SPD page reset stopped: selected SLOT not acknowledged')
        time.sleep(reg_pause_time)
           
    @staticmethod
    def spd_slots(bsel, bext):
        # [(bsel, bext, slot index)] ; slot index 4 = SLOT 0 (ext port)
        slots = [(0x1 << i, 0, i) for i in range(0, 4) if bsel & (0x1 << i)]
        if bext & 0x1:
            slots.append((0, 1, 4))
        return slots

    @staticmethod
    def slot_acked(num, ext, si):
        # The firmware only reports the ports it actually accessed.
        return bool(ext.value & 0x1) if si == 4 else bool(num.value & (0x1 << si))

    def read_spd_slot(self, sbsel, sbext, si, progress=None):
        # Read the whole 1024-byte SPD of ONE slot. Read_Info32 only returns the data of the
        # first selected port, so every slot has to be read on its own. Abort on the first
        # failed transaction: a late reply must not be mistaken for the next command's reply.
        ui = self.ui
        Num = c_ubyte(0)
        Num_ext = c_ubyte(0)
        result = [0] * 1024
        for h in range(0, 8):
            for i in range(0, 4):
                data = (c_ubyte * 32)()
                Num.value = 0
                Num_ext.value = 0
                ret = ui.lib.Read_Info32(pointer(ui.io_handle_t), sbsel, sbext, h, i, byref(data), byref(Num), byref(Num_ext))
                if not ret or ui.io_handle_t.bResendFlag:
                    raise RuntimeError('SPD Verify stopped on %s page %d offset 0x%02X: USB send/reply failed; remaining SLOTs not verified; reconnect before retrying' % (ui.slot_label(si), h, i * 32))
                if not self.slot_acked(Num, Num_ext, si):
                    raise RuntimeError('SPD Verify stopped on %s page %d offset 0x%02X: SLOT not acknowledged; remaining SLOTs not verified' % (ui.slot_label(si), h, i * 32))
                index = h * 128 + i * 32
                result[index:index + 32] = list(data)
                if progress is not None:
                    progress(h * 4 + i + 1)
        return result

    @Slot()
    @worker_task
    def write_spd_from_file(self):
        try:
            ui = self.ui
            bsel, bext = ui.board_select()
            slots = self.spd_slots(bsel, bext)
            expected = [v & 0xFF for v in ui.spd_table_w_value]
            Num = c_ubyte(0)
            Num_ext = c_ubyte(0)

            self.update_progress_signal.emit(0, "Preparing")

            # A slot still in LDROM is skipped silently by the firmware: bring it back to APROM first.
            boot = ui.get_boot(bsel, bext, Num, Num_ext)
            if ui.io_handle_t.bResendFlag:
                raise RuntimeError('SPD preparation stopped: USB boot-state reply failed; reconnect before retrying')
            if any(((boot >> (8 * si)) & 0xFF) == BOOT_LDROM for _, _, si in slots):
                print("--- Selected SLOT is in LDROM, jump to APROM ---")
                ret = ui.lib.Jump_Code(pointer(ui.io_handle_t), bsel, bext, 0x0)
                if not ret or ui.io_handle_t.bResendFlag:
                    raise RuntimeError('SPD preparation stopped: jump to APROM failed; reconnect before retrying')

            failed = {}    # slot index -> reason
            print("--- Write SPD Start ---")
            self.update_progress_signal.emit(0, "Writing")
            for h in range(0, 8):
                for i in range(0, 4):
                    index = h * 128 + i * 32
                    data = (c_ubyte * 32)()
                    for c_index, value in enumerate(expected[index:index + 32]):
                        data[c_index] = value
                    Num.value = 0
                    Num_ext.value = 0
                    ret = ui.lib.Write_Info32(pointer(ui.io_handle_t), bsel, bext, h, i, byref(data), byref(Num), byref(Num_ext))
                    if not ret or ui.io_handle_t.bResendFlag:
                        raise RuntimeError('SPD programming stopped at page %d offset 0x%02X: USB send/reply failed; no further writes or Verify sent; reconnect before retrying' % (h, i * 32))
                    for _, _, si in slots:
                        if not self.slot_acked(Num, Num_ext, si):
                            raise RuntimeError('SPD programming stopped on %s page %d offset 0x%02X: write not acknowledged; no further writes or Verify sent' % (ui.slot_label(si), h, i * 32))
                    time.sleep(pause_time)
                    self.update_progress_signal.emit(int((h * 4 + i + 1) * 100 / 32), "Writing")

            self.Reset_SPD_page(bsel, bext)
            time.sleep(0.3)    # let the last NVM page write finish
            print("--- Write SPD Finish ---")

            print("--- Verify SPD Start ---")
            self.update_progress_signal.emit(0, "Verifying")
            total = 32 * len(slots)
            for n, (sbsel, sbext, si) in enumerate(slots):
                if si in failed:
                    continue
                base = n * 32
                readback = self.read_spd_slot(sbsel, sbext, si,
                    lambda c, base=base: self.update_progress_signal.emit(int((base + c) * 100 / total), "Verifying"))
                diff = [k for k in range(0, 1024) if readback[k] != expected[k]]
                if diff:
                    k = diff[0]
                    failed[si] = '%d byte(s) mismatch, first at 0x%03X (read 0x%02X, expected 0x%02X)' % (len(diff), k, readback[k], expected[k])
            self.Reset_SPD_page(bsel, bext)
            time.sleep(0.3)

            for _, _, si in slots:
                if si in failed:
                    print("Verify %s: Fail - %s" % (ui.slot_label(si), failed[si]))
                else:
                    print("Verify %s: Success" % ui.slot_label(si))

            if failed:
                print("--- Verify SPD Finish, Wrong ---")
                lines = ['%s: %s' % (ui.slot_label(si), failed[si]) for si in sorted(failed)]
                self.error.emit('SPD programming FAILED:\n' + '\n'.join(lines))
            else:
                print("--- Verify SPD Finish, Correct ---")
                self.update_progress_signal.emit(100, "Verifying")
                self.end_signal.emit()
            self.finished.emit()

        except Exception as e:
            print(f"An exception occurred: {e}")
            self.error.emit(str(e))

class Main_Ui(QMainWindow, Ui_MainWindow):
    # Emitted (from any thread) when the control board stops answering while the UI shows Connected.
    board_lost = Signal()

    def __init__(self):
        QMainWindow.__init__(self) # Call the inherited classes __init__ method

        self.setupUi(self)
        # The log must never take the focus: the outer scroll area would scroll down to it when the
        # focused button gets disabled while an operation is running.
        self.text_browser.setFocusPolicy(Qt.NoFocus)
        self.s_state = 0
        self.a_state = 0
        self.h_state = 0

        if APP_MODE:
            base_path = os.path.dirname(sys.executable)
            image_path = os.path.join(base_path, 'image', 'Nuvoton.png')
        else:
            image_path = './image/Nuvoton.png'

        avail = self.screen().availableGeometry()
        self.resize(min(1250, avail.width()), min(1000, avail.height()))

        self.pixmap = QPixmap(image_path)
        self.label_nuvoton.setPixmap(self.pixmap)
        self.label_nuvoton.setMaximumSize(QSize(1200, 40))
        
        self.setWindowTitle("Nuvoton NuDIMM_Gang v" + version_number_major + "." + version_number_minor)
        
        self._original_stdout = sys.stdout
        self.outputStream = EmittingStream(textWritten=self.normalOutputWritten)
        sys.stdout = self.outputStream
        
        # Offline window file paths (kept here so Save/Load Setting can persist them)
        self.offline_ap_path = ''
        self.offline_spd_path = ''
        # SPD file loaded in the SPD tab (lineEdit_spd no longer exists in the UI)
        self.spd_path = ''

        self.connect_flag = False
        self._usb_action_busy = False   # guards GUI-thread USB actions (see usb_action)
        self._cooldown = False          # True for a short time after a result window was closed
        self.active_i2c_clock = I2C_CLOCK_TABLE[2]   # I2C clock (Hz) applied at the last connect
        self.board_ui_on = False     # True while the UI shows Connected
        self.jump_sent = False       # True once Ui_jump_ld has sent the jump-to-LDROM command

        self.io_handle_t = io_handle_t()
        self.io_handle_t.dev_open = False
        self.io_handle_t.bResendFlag = False
        self.io_handle_t.m_uCmdIndex = 1
        self.io_handle_t.m_usCheckSum = 0
        self.io_handle_t.ac_buffer = (c_ubyte*(pack_size + 1))()

        self.DEV_IO = DEV_IO()
        
        #USB Version
        self.USB_dev_io = USB_dev_io()
        
        if os.name == 'nt':  # Windows
            self.lib = LockedLib(ctypes.cdll.LoadLibrary('./Gang_USB_Lib.dll'))
            #self.lib = ctypes.cdll.LoadLibrary('./ISPLib.dll') 
        
        self.m_ulDeviceID = 0x0
        self.chip_type = 0x0
        self.memory_size = 0
        self.aprom_size = 0
        self.nvm_size = 0
        self.page_size = 0
        self.config = (c_uint * 2)(0xFFFFFFFF,0xFFFFFFFF)
        
        self.isNUC1264 = False
        
        self.update_disconnected_status()
        
        self.read_count = 0
        self.verify = [True, True, True, True, True]
        self.spd_table_w_value = [0xFF] * 1024
        self.spd_table_f_value = [0xFF] * 1024
        self.offline_result = (False, '')

        self.btn_connect.clicked.connect(self.Ui_open)
        self.board_lost.connect(self.on_board_lost)
        
        self.checkBox_slot_all.clicked.connect(self.check_all)
        self.checkBox2_slot_all.clicked.connect(self.check2_all)
        
        self.radioButton_slot_1.clicked.connect(self.radio_spd)
        self.radioButton_slot_2.clicked.connect(self.radio_spd)
        self.radioButton_slot_3.clicked.connect(self.radio_spd)
        self.radioButton_slot_4.clicked.connect(self.radio_spd)
        self.radioButton_slot_0.clicked.connect(self.radio_spd)
        self.radioButton_slot_all.clicked.connect(self.spd_file_get)
        
        self.btn_ap.clicked.connect(self.iniBrowseAPROM)
        self.btn_spd.clicked.connect(self.iniBrowseSPD)
        self.btn_export.clicked.connect(self.exportSPD)
        self.btn_program_ap.clicked.connect(self.Write_Choice_AP)
        self.btn_program_spd.clicked.connect(self.Write_Choice_SPD)
        
        opts = QtCore.Qt.FindChildrenRecursively
        spinboxes = self.findChildren(QtWidgets.QSpinBox, options=opts)
        for box in spinboxes:
            box.wheelEvent = lambda *event: None
            
        comboboxes = self.findChildren(QtWidgets.QComboBox, options=opts)
        for box in comboboxes:
            box.wheelEvent = lambda *event: None
            
        tabwidgets = self.findChildren(QtWidgets.QTabWidget, options=opts)
        for tab in tabwidgets:
            tab.tabBar().installEventFilter(self)

        self.i2c_clock_actions = {
            self.action100k: 100000,
            self.action200k: 200000,
            self.action400k: 400000,
        }
        self.i2c_clock_group = QActionGroup(self)
        self.i2c_clock_group.setExclusive(True)
        for act in self.i2c_clock_actions:
            self.i2c_clock_group.addAction(act)
        self.action400k.setChecked(True)
        
        self.actionSave_Setting.triggered.connect(self.Save_Setting)
        self.actionLoad_Setting.triggered.connect(self.Load_Setting)
        self.actionView_SPD_Detail.triggered.connect(self.show_spd_detail)
        self.actionOffline_Mode_Setting.triggered.connect(self.show_offline)
        
        self.actionVersion.triggered.connect(self.showVersion)
        self.actionUser_Manual.triggered.connect(self.showUM)
        
        self.getConfig()
        
        self.worker = None
        
        self.is_working = False
        self.reconnect_required = False
        self._worker_failed = False
        self._pending_error = None
        self._pending_success = False

        self.lib.ISP_GetVersion.restype = c_ubyte
        self.lib.ISP_GetDeviceID.restype = c_uint
        self.lib.Get_Boot.restype = c_ulonglong
        self.lib.Get_Version.restype = c_ulonglong
        self.lib.Get_FWBuild.restype = c_uint
        self.lib.Read_Reg.restype = c_ulonglong
        self.lib.Verify_APROM_Checksum.restype = c_ulonglong
    
    def eventFilter(self, obj, event):
        if isinstance(obj, QtWidgets.QTabBar):
            if event.type() == QtCore.QEvent.Wheel:
                return True

        return super().eventFilter(obj, event)
    
    def DEV_IO_setting(self):
        self.DEV_IO.init = VOIDFUNCTYPE(self.USB_dev_io.USB_init)
        self.DEV_IO.open = UINTFUNCTYPE(self.USB_dev_io.USB_open)
        self.DEV_IO.close = VOIDFUNCTYPE(self.USB_dev_io.USB_close)
        self.DEV_IO.read = RWFUNCTYPE(self.USB_dev_io.USB_read)
        self.DEV_IO.write = RWFUNCTYPE(self.USB_dev_io.USB_write)
        
        self.io_handle_t.m_dev_io = self.DEV_IO
        
    @usb_action
    def Ui_open(self):
        self.DEV_IO_setting()
        
        self.lib.ISP_Open.argtypes = [POINTER(io_handle_t)]
        self.lib.ISP_Open.restype = c_uint
        
        self.text_browser.clear()
        
        if not self.connect_flag:
            self.connect_flag = True
            self.worker = Worker(self)
            self.worker.clock = self.get_i2c_clock()
            self.active_i2c_clock = self.worker.clock
            self.worker.scan_done_signal.connect(self.on_scan_done)
            self.label_connect.setText('Status: <font color="orange">Connecting...<font>')
            self.setup_worker_thread(self.worker.connect_scan)
        else:
            self.connect_flag = False
            self.update_disconnected_status()

    @Slot(object)
    def on_scan_done(self, res):
        # GUI thread: show the result of Worker.connect_scan.
        if not res.get('ok'):
            self.connect_flag = False
            if res.get('reason') == 'connect':
                print("Connect to DDR5 Control Board Fail")
                self.update_disconnected_status()
                return
            self.update_disconnected_status()
            print("--- SLOT scan failed ---")
            QMessageBox.warning(None, 'Warning',
                'The control board or SLOT scan did not produce a valid, stable response.\n'
                'This can happen immediately after power-on while the board is starting.\n\n'
                'Wait a few seconds and connect again. If it persists, lower the I2C clock '
                'or check the DIMMs and USB connection.\n'
                'Current I2C clock: %d kHz.'
                % (self.get_i2c_clock() // 1000))
            return

        self.connect_flag = True
        self.reconnect_required = False
        self.label_connect.setText('Status: <font color="green">Connected<font>')
        self.btn_connect.setText("Disconnect")
        self.menuI2C_Clock_Setting.menuAction().setEnabled(False)
        self.board_ui_on = True
        if res['fw_ver'] < FW_VER_VOLATILE_CLOCK:
            QMessageBox.warning(None, 'Warning',
                'Control board firmware 0x%02X is older than 0x%02X.\n'
                'The I2C clock is stored in Flash by this firmware and the offline '
                'I2C CLOCK menu is not available. Please update the firmware.'
                % (res['fw_ver'], FW_VER_VOLATILE_CLOCK))

        for i in range(1, 6):
            slot = res['slots'][i]
            kind = slot['kind']
            frame_slot = self.__dict__[f'Slot_{i%5}_2']
            label_slot = self.__dict__[f'label_slot_{i%5}']
            label_rom = self.__dict__[f'label_slot_{i%5}_rom']
            label_fw = self.__dict__[f'label_slot_{i%5}_fw']
            label_info = self.__dict__[f'label_slot_{i%5}_info']
            fw_text, info_text = None, None
            if kind == 'LDROM':
                frame_slot.setStyleSheet(".QFrame { border: 2px solid red; }")
                label_slot.setText("Connected")
                label_rom.setText("Boot: LDROM")
                fw_text = "FW Version: " + slot['ver']
                info_text = "Build Date: " + slot['build']
            elif kind == 'APROM':
                frame_slot.setStyleSheet(".QFrame { border: 2px solid red; }")
                label_slot.setText("Connected")
                label_rom.setText("Boot: APROM")
                if slot['fw'] is not None:
                    fw_text = "FW Version: " + slot['fw']
                if slot['cid'] is not None:
                    info_text = "Customer ID: " + slot['cid']
            elif kind == 'HUB':
                frame_slot.setStyleSheet(".QFrame { border: 2px solid blue; }")
                label_slot.setText("Connected (SPD Hub)")
                label_rom.setText("Boot: SPD Hub Only")
            else:
                frame_slot.setStyleSheet(".QFrame { border: 2px solid gray; }")
                label_slot.setText("Not Connected")
                label_rom.setText("Boot: None")
            connected = kind != 'NONE'
            label_slot.setStyleSheet("color: black;" if connected else "color: gray;")
            label_rom.setStyleSheet("color: black;" if connected else "color: gray;")
            label_fw.setText(fw_text if fw_text is not None else "FW Version: NAN")
            label_fw.setStyleSheet("color: black;" if fw_text is not None else "color: gray;")
            if kind == 'LDROM' and info_text is None:
                info_text = "Build Date: NAN"
            label_info.setText(info_text if info_text is not None else "Customer ID: NAN")
            label_info.setStyleSheet("color: black;" if info_text is not None else "color: gray;")

        self.a_state = res['a_state']
        self.h_state = res['h_state']
        self.update_slot_state(self.h_state, res.get('selected_mask', 0))
        print("--- Get SLOT information Finish ---")

    @Slot(object)
    def on_slot_refresh_done(self, res):
        if res.get('ok'):
            self.on_scan_done(res)
            return
        self.refresh_slot_boot_ui(
            {'num': 0, 'num_ext': 0, 'states': (None, None, None, None, None)}, 0
        )
    
    def update_disconnected_status(self):
        self.lib.ISP_Close.argtypes = [POINTER(io_handle_t)]
        self.lib.ISP_Close.restype = None
        
        self.lib.ISP_Close(byref(self.io_handle_t))
        self.board_ui_on = False
        self.label_connect.setText('Status: <font color="red">Disconnected<font>')
        
        self.btn_connect.setText("Connect")
        self.menuI2C_Clock_Setting.menuAction().setEnabled(True)
        self.update_slot_state(0, 0)
        self.a_state = 0
        self.h_state = 0
        self.s_state = 0
        label_t = ["Customer ID: ", "Chip ID: ", "LED ID: ", "Project ID: ", "FT ID: "]
        for i in range(0, 5):
            getattr(self, f'label_slot_{i}').setText(f"Not Connected")
            getattr(self, f'label_slot_{i}_rom').setText(f"Boot Status: None")
            getattr(self, f'label_slot_{i}_fw').setText(f"FW Version: NAN")
            getattr(self, f'Slot_{i}_2').setStyleSheet(".QFrame { border: 2px solid gray; }")
            getattr(self, f'label_slot_{i}').setStyleSheet("color: gray;")
            getattr(self, f'label_slot_{i}_rom').setStyleSheet("color: gray;")
            getattr(self, f'label_slot_{i}_fw').setStyleSheet("color: gray;")
            getattr(self, f'label_slot_{i}_info').setText("Customer ID: NAN")
            getattr(self, f'label_slot_{i}_info').setStyleSheet("color: gray;")

    def check_all(self):
        if self.checkBox_slot_all.isChecked():
            self.checkBox_slot_1.setChecked(self.checkBox_slot_1.isEnabled())
            self.checkBox_slot_2.setChecked(self.checkBox_slot_2.isEnabled())
            self.checkBox_slot_3.setChecked(self.checkBox_slot_3.isEnabled()) 
            self.checkBox_slot_4.setChecked(self.checkBox_slot_4.isEnabled())
            self.checkBox_slot_0.setChecked(self.checkBox_slot_0.isEnabled())
        else:
            self.checkBox_slot_1.setChecked(False)
            self.checkBox_slot_2.setChecked(False)
            self.checkBox_slot_3.setChecked(False) 
            self.checkBox_slot_4.setChecked(False)
            self.checkBox_slot_0.setChecked(False)
            
    def check2_all(self):
        if self.checkBox2_slot_all.isChecked():
            self.checkBox2_slot_1.setChecked(self.checkBox2_slot_1.isEnabled())
            self.checkBox2_slot_2.setChecked(self.checkBox2_slot_2.isEnabled())
            self.checkBox2_slot_3.setChecked(self.checkBox2_slot_3.isEnabled()) 
            self.checkBox2_slot_4.setChecked(self.checkBox2_slot_4.isEnabled())
            self.checkBox2_slot_0.setChecked(self.checkBox2_slot_0.isEnabled())
        else:
            self.checkBox2_slot_1.setChecked(False)
            self.checkBox2_slot_2.setChecked(False)
            self.checkBox2_slot_3.setChecked(False) 
            self.checkBox2_slot_4.setChecked(False)
            self.checkBox2_slot_0.setChecked(False)
    
    def update_slot_state(self, asel, bsel):
        self.checkBox_slot_1.setChecked(bsel & 0x1)
        self.checkBox_slot_2.setChecked(bsel & 0x2)
        self.checkBox_slot_3.setChecked(bsel & 0x4) 
        self.checkBox_slot_4.setChecked(bsel & 0x8)
        self.checkBox_slot_0.setChecked(bsel & 0x10) 
        self.checkBox_slot_all.setChecked(bsel == asel and bsel != 0) 
        self.checkBox_slot_1.setEnabled(asel & 0x1)
        self.checkBox_slot_2.setEnabled(asel & 0x2)
        self.checkBox_slot_3.setEnabled(asel & 0x4) 
        self.checkBox_slot_4.setEnabled(asel & 0x8)
        self.checkBox_slot_0.setEnabled(asel & 0x10)
        self.checkBox_slot_all.setEnabled(True) 
        self.checkBox2_slot_1.setChecked(bsel & 0x1)
        self.checkBox2_slot_2.setChecked(bsel & 0x2)
        self.checkBox2_slot_3.setChecked(bsel & 0x4) 
        self.checkBox2_slot_4.setChecked(bsel & 0x8)
        self.checkBox2_slot_0.setChecked(bsel & 0x10) 
        self.checkBox2_slot_all.setChecked(bsel == asel and bsel != 0) 
        self.checkBox2_slot_1.setEnabled(asel & 0x1)
        self.checkBox2_slot_2.setEnabled(asel & 0x2)
        self.checkBox2_slot_3.setEnabled(asel & 0x4) 
        self.checkBox2_slot_4.setEnabled(asel & 0x8)
        self.checkBox2_slot_0.setEnabled(asel & 0x10)
        self.checkBox2_slot_all.setEnabled(True) 
        self.radioButton_slot_1.setEnabled(asel & 0x1)
        self.radioButton_slot_2.setEnabled(asel & 0x2)
        self.radioButton_slot_3.setEnabled(asel & 0x4)
        self.radioButton_slot_4.setEnabled(asel & 0x8)
        self.radioButton_slot_0.setEnabled(asel & 0x10)

    def refresh_slot_boot_ui(self, snapshot, selected_mask=0):
        present_mask = snapshot['num'] | ((snapshot['num_ext'] & 0x01) << 4)
        aprom_capable = 0
        for i, state in enumerate(snapshot['states']):
            if state in (BOOT_APROM, BOOT_LDROM):
                aprom_capable |= 1 << i
            display_index = (i + 1) % 5
            frame = getattr(self, f'Slot_{display_index}_2')
            label_slot = getattr(self, f'label_slot_{display_index}')
            label_rom = getattr(self, f'label_slot_{display_index}_rom')
            label_fw = getattr(self, f'label_slot_{display_index}_fw')
            label_info = getattr(self, f'label_slot_{display_index}_info')
            if state == BOOT_APROM:
                frame.setStyleSheet('.QFrame { border: 2px solid red; }')
                label_slot.setText('Connected')
                label_rom.setText('Boot: APROM')
                label_info.setText('Customer ID: NAN')
            elif state == BOOT_LDROM:
                frame.setStyleSheet('.QFrame { border: 2px solid red; }')
                label_slot.setText('Connected')
                label_rom.setText('Boot: LDROM')
                label_info.setText('Build Date: NAN')
            elif state == BOOT_HUB_ONLY:
                frame.setStyleSheet('.QFrame { border: 2px solid blue; }')
                label_slot.setText('Connected (SPD Hub)')
                label_rom.setText('Boot: SPD Hub Only')
                label_info.setText('Customer ID: NAN')
            else:
                frame.setStyleSheet('.QFrame { border: 2px solid gray; }')
                label_slot.setText('Not Connected')
                label_rom.setText('Boot: None')
                label_info.setText('Customer ID: NAN')
            connected = state is not None
            label_slot.setStyleSheet('color: black;' if connected else 'color: gray;')
            label_rom.setStyleSheet('color: black;' if connected else 'color: gray;')
            label_fw.setText('FW Version: NAN')
            label_fw.setStyleSheet('color: gray;')
            label_info.setStyleSheet('color: gray;' if state in (None, BOOT_HUB_ONLY) else 'color: black;')

        self.a_state = aprom_capable
        self.h_state = present_mask
        self.update_slot_state(present_mask, selected_mask & present_mask)
                 
    def refresh_slot_enable(self):
        asel = self.h_state
        for prefix in ('checkBox_slot_', 'checkBox2_slot_'):
            for i in range(1, 5):
                getattr(self, f'{prefix}{i}').setEnabled(bool(asel & (1 << (i - 1))))
            getattr(self, f'{prefix}0').setEnabled(bool(asel & 0x10))
            getattr(self, f'{prefix}all').setEnabled(True)
        for i in range(1, 5):
            getattr(self, f'radioButton_slot_{i}').setEnabled(bool(asel & (1 << (i - 1))))
        self.radioButton_slot_0.setEnabled(bool(asel & 0x10))

    def get_i2c_clock(self):
        for act, clk in self.i2c_clock_actions.items():
            if act.isChecked():
                return clk
        return I2C_CLOCK_TABLE[2]

    def set_i2c_clock(self, clock):
        for act, clk in self.i2c_clock_actions.items():
            if clk == clock:
                act.setChecked(True)
    
    def update_flash(self):
        chip_name, chip_type, aprom_size, nvm_size, nvm_addr, page_size = GetStaticInfo(self, self.m_ulDeviceID, self.config)
        self.chip_type = chip_type
        self.memory_size = aprom_size + nvm_size
        self.page_size = page_size
        self.aprom_size = aprom_size
        self.nvm_size = nvm_size
        
    def board_select(self):
        bsel = 0
        bext = 0
        if self.checkBox_slot_1.isChecked():
            bsel += 0x1
        if self.checkBox_slot_2.isChecked():
            bsel += 0x2
        if self.checkBox_slot_3.isChecked():
            bsel += 0x4
        if self.checkBox_slot_4.isChecked():
            bsel += 0x8  
            
        if self.checkBox_slot_0.isChecked():
            bext = 0x1
        
        self.s_state = (self.s_state & ~(0x1F)) | bsel | (bext << 4)
        return bsel, bext
        
    def board_select_2(self):
        bsel = 0
        bext = 0
        if self.checkBox2_slot_1.isChecked():
            bsel += 0x1
        if self.checkBox2_slot_2.isChecked():
            bsel += 0x2
        if self.checkBox2_slot_3.isChecked():
            bsel += 0x4
        if self.checkBox2_slot_4.isChecked():
            bsel += 0x8  
            
        if self.checkBox2_slot_0.isChecked():
            bext = 0x1
        
        self.s_state = (self.s_state & ~(0x1F)) | bsel | (bext << 4)
        return bsel, bext
        
    def board_select_solo(self):
        bsel = 0
        if self.radioButton_slot_1.isChecked():
            bsel = 0x1
        elif self.radioButton_slot_2.isChecked():
            bsel = 0x2
        elif self.radioButton_slot_3.isChecked():
            bsel = 0x4
        elif self.radioButton_slot_4.isChecked():
            bsel = 0x8
        elif self.radioButton_slot_0.isChecked():
            bsel = 0x10
        return bsel
        
    def reverse_single(self, bsel, bext):
        if bext == 1:
            return 4
        elif bsel == 8:
            return 3
        elif bsel == 4:
            return 2
        elif bsel == 2:
            return 1
        elif bsel == 1:
            return 0
        
    def slot_mask(self, prefix):
        mask = 0
        for i in range(1, 5):
            if getattr(self, f'{prefix}{i}').isChecked():
                mask |= 1 << (i - 1)
        if getattr(self, f'{prefix}0').isChecked():
            mask |= 0x10
        return mask

    def apply_slot_mask(self, prefix, mask, avail):
        mask &= avail
        for i in range(1, 5):
            getattr(self, f'{prefix}{i}').setChecked(bool(mask & (1 << (i - 1))))
        getattr(self, f'{prefix}0').setChecked(bool(mask & 0x10))
        getattr(self, f'{prefix}all').setChecked(mask == avail and avail != 0)
        return 
                   
    @usb_action
    def Write_Choice_AP(self):
        self.text_browser.clear() 
        b_second = time.time()
        if self.check_connect_board(): 
            f_second = time.time()
            bsel, bext = self.board_select_2()
            selected_mask = bsel | (bext << 4)
            if not selected_mask:
                QMessageBox.warning(None, 'Warning', 'Please select at least one SLOT.')
                return
            snapshot = self.get_stable_boot(bsel=0x0F, bext=0x01, attempts=4, stable_samples=2)
            if snapshot is None:
                QMessageBox.warning(None, 'Warning', 'The SLOT boot state is not stable. Reconnect and try again.')
                return
            self.refresh_slot_boot_ui(snapshot, selected_mask)
            present_mask = snapshot['num'] | ((snapshot['num_ext'] & 0x01) << 4)
            if selected_mask & ~present_mask:
                QMessageBox.warning(None, 'Warning', 'A selected SLOT is no longer detected. Check SLOT status and select again.')
                return
            nvt_mask = sum((1 << i) for i, state in enumerate(snapshot['states']) if state in (BOOT_APROM, BOOT_LDROM))
            if selected_mask & ~nvt_mask:
                QMessageBox.warning(None, 'Warning', 'APROM programming is only available on SLOTs with a Nuvoton device.')
                return
            ok, msg = self.validate_aprom_file()
            if not ok:
                reply = QMessageBox.warning(None, 'Warning', msg)
                return
            sel = bsel | (bext << 4)
            if (sel & ~self.a_state) != 0:
                reply = QMessageBox.warning(None, 'Warning', 'APROM programming is only available on SLOTs with a Nuvoton device. Please deselect SLOTs that only have an SPD Hub.')
                return
            if self.Ui_jump_ld():
                ok, msg = self.check_aprom_match()
                if not ok:
                    self.Ui_jump_ap()
                    reply = QMessageBox.warning(None, 'Warning', msg)
                    return
                self.Write_Online()
            elif self.jump_sent:
                self.Ui_jump_ap()
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            
    @usb_action
    def Write_Choice_SPD(self):
        self.text_browser.clear() 
        b_second = time.time()
        if self.check_connect_board(): 
            f_second = time.time()
            bsel, bext = self.board_select()
            self.WriteSPD() 
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            
    def Write_Online(self):
        if self.is_working or self._cooldown or self.reconnect_required:
            return
        self.text_browser.clear()
        if self.check_connect_board():    
            self.worker = Worker(self)
            self.setup_worker_thread(self.worker.write_aprom_online)
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            
    def ReadSPD(self):
        if self.is_working or self._cooldown or self.reconnect_required:
            return
        self.text_browser.clear()
        if self.check_connect_board():
            self.worker = Worker(self)
            self.setup_worker_thread(self.worker.read_spd)
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            
    def WriteSPD(self):
        if self.is_working or self._cooldown or self.reconnect_required:
            return
        self.text_browser.clear()
        if self.check_connect_board():
            bsel, bext = self.board_select()
            if bsel == 0 and bext == 0:
                QMessageBox.warning(None, 'Warning', 'Please select SLOT!')
                return
            self.setConfig()
            self.worker = Worker(self)
            self.setup_worker_thread(self.worker.write_spd_from_file)
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            
    def exportSPD(self):
        filename = ""
        # Fix for crash in X on Ubuntu 14.04
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(filter = "spd(*.spd)")
        if filename != "":
            self.setConfig()
            values = [v & 0xFF for v in self.spd_table_w_value]
            lines = [' ' + ' '.join('%02X' % b for b in values[i:i + 16])
                    for i in range(0, len(values), 16)]
            try:
                with open(filename, 'w', encoding='utf-8', newline='\n') as f:
                    f.write('\n'.join(lines) + '\n')
            except OSError as e:
                QMessageBox.warning(None, 'Error', f'Failed to export SPD file:\n{e}')
                return
        
            
    def setup_worker_thread(self, worker_function, next_worker_function = None, end = None, setup = None):
        if self.is_working:
            raise BoardBusy()
        self.is_working = True
        self._worker_failed = False
        self._pending_error = None
        self._pending_success = False
        self._config_refresh_pending = False
        self.next_worker_function = next_worker_function
        self.end = end
        self.thread = QThread()
        self.worker.moveToThread(self.thread)
        # Connect signals and slots
        self.thread.started.connect(worker_function)
        self.worker.exited.connect(self.thread.quit)
        self.worker.exited.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.worker_finished)
        self.thread.finished.connect(self.thread.deleteLater)
        self.worker.update_progress_signal.connect(self.update_progress)
        self.worker.update_table_signal.connect(self.update_table)
        self.worker.slot_refresh_signal.connect(self.on_slot_refresh_done)
        self.worker.change_table_signal.connect(self.request_config_refresh)
        self.worker.end_signal.connect(self.Online_End)
        self.worker.error.connect(self.handle_error)
        
        self.set_all_button(False)
        if setup is not None:
            setup(self.worker)
            
        # Start the thread
        self.thread.start()
        
    def request_config_refresh(self):
        # Defer widget updates until the worker thread and its QObject have exited.
        self._config_refresh_pending = True

    def worker_finished(self):
        # Only real QThread completion releases busy state; an error signal does not.
        self.is_working = False
        if self._config_refresh_pending:
            self._config_refresh_pending = False
            self.getConfig()

        if self.next_worker_function == 'j' and not self._worker_failed:
            self.jump_aprom()
        message = self._pending_error
        success = self._pending_success and not self._worker_failed
        self._pending_error = None
        self._pending_success = False
        if message or success:
            self.start_cooldown()
            QMessageBox.warning(None, 'Error' if message else 'Warning',
                                message or 'Online Programming Finish!')
        elif not self._cooldown:
            self.set_all_button(True)
        
    def Online_End(self):
        if self.is_working:
            self._pending_success = True
            return
        self.start_cooldown()
        QMessageBox.warning(None, 'Warning', 'Online Programming Finish!')

    def jump_aprom(self):
        if self.check_connect_board():
            bsel, bext = self.board_select_2()    # APROM slot group
            boot_select = 0                
            Num = c_ubyte(0)
            Num_ext = c_ubyte(0)
            boot = self.get_boot(bsel, bext, Num, Num_ext)
            print("--- Try to Jump Code ---")   
            self.lib.Jump_Code(pointer(self.io_handle_t), bsel, bext, boot_select)
            print("--- Jump Code Send ---") 
            time.sleep(1)
            self.Online_End()
            
    def lock_radio(self):
        self.radioButton_slot_1.setEnabled(False)
        self.radioButton_slot_2.setEnabled(False)
        self.radioButton_slot_3.setEnabled(False)
        self.radioButton_slot_4.setEnabled(False)
        self.radioButton_slot_0.setEnabled(False)    
        
    @usb_action
    def radio_spd(self):
        if self.check_connect_board(): 
            self.lock_radio()
            self.ReadSPD()
    
    def Ui_jump_ap(self):
        self.text_browser.clear()
        if self.check_connect_board():
            bsel, bext = self.board_select_2()
            if (bsel == 0 and bext == 0):
                reply = QMessageBox.warning(None, 'Warning', 'Please select SLOT!')
                return False
            if not self.check_connect_slot(bsel, bext):
                reply = QMessageBox.warning(None, 'Warning', 'Please check selected SLOT is connected!')
                return False
            print("--- Try to Jump Code ---")   
            ok = self.jump_and_wait(bsel, bext, 0x0)
            print("--- Jump Code Send ---")  
            
            if not ok:
                reply = QMessageBox.warning(None, 'Warning', 'NuDIMM-Gang ISP is only open for Nuvoton DIMM')
                return False
            self.refresh_slot_info(bsel, bext)
            return True
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            return False
            
    def Ui_jump_ld(self):
        self.text_browser.clear()
        self.jump_sent = False
        if self.check_connect_board():
            bsel, bext = self.board_select_2()
            if (bsel == 0 and bext == 0):
                reply = QMessageBox.warning(None, 'Warning', 'Please select SLOT!')
                return False
            if not self.check_connect_slot(bsel, bext):
                reply = QMessageBox.warning(None, 'Warning', 'Please check selected SLOT is connected!')
                return False
            self.jump_sent = True    # from here on the slots may have been switched to LDROM
            
            print("--- Try to Jump Code ---") 
            ok = self.jump_and_wait(bsel, bext, 0x1)
            print("--- Jump Code Send ---")   
            
            if not ok:
                reply = QMessageBox.warning(None, 'Warning', 'NuDIMM-Gang ISP is only open for Nuvoton DIMM')
                return False
            self.refresh_slot_info(bsel, bext)
            return True
        else:
            reply = QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            return False 

    def aprom_magic_type(self):
        filename = self.lineEdit_ap.text()
        if not filename or not os.path.isfile(filename):
            return None
        try:
            with open(filename, 'rb') as fp:
                fp.seek(APROM_MAGIC_OFFSET)
                raw = fp.read(4)
        except OSError:
            return None
        if len(raw) < 4:
            return None
        magic = int.from_bytes(raw, 'little')
        #print(magic)
        if magic == APROM_MAGIC_NUC1264:
            return 'NUC1264'
        if magic == APROM_MAGIC_NUC1263:
            return 'NUC1263'
        return None

    def slot_label(self, i):
        return 'SLOT 0' if i == 4 else f'SLOT {i + 1}'

    def aprom_slot_types(self):
        bsel, bext = self.board_select_2()
        Num = c_ubyte(0)
        Num_ext = c_ubyte(0)
        version = self.lib.Get_Version(pointer(self.io_handle_t), bsel, bext, byref(Num), byref(Num_ext)) & 0xFFFFFFFFFF
        types = {}
        for i in range(0, 5):
            selected = (bsel & (0x1 << i)) if i < 4 else (bext & 0x1)
            if not selected:
                continue
            vbyte = (version >> (8 * i)) & 0xFF
            #print("vbyte = " + str(vbyte))
            if vbyte == 0xB3:
                types[i] = 'NUC1264'
            elif vbyte in (0xB0, 0xB1, 0xB2):
                types[i] = 'NUC1263'
            else:
                types[i] = None
        return types

    def check_aprom_match(self):
        magic_type = self.aprom_magic_type()
        if magic_type is None:
            return False, ('APROM magic number at 0x%X is not a valid '
                           'NUC1263/NUC1264 image!' % APROM_MAGIC_OFFSET)

        slot_types = self.aprom_slot_types()
        if not slot_types:
            return False, 'No selected SLOT is in LDROM to verify the chip type!'

        unknown = [i for i, t in slot_types.items() if t is None]
        if unknown:
            names = ', '.join(self.slot_label(i) for i in sorted(unknown))
            return False, (f'Cannot identify the chip type on {names}. '
                           'Programming blocked.')

        present = set(slot_types.values())
        if len(present) > 1:
            return False, ('Selected SLOTs mix ' + ' + '.join(sorted(present)) +
                           '. Program NUC1263 and NUC1264 separately.')

        chip_type = present.pop()
        if magic_type != chip_type:
            return False, (f'APROM file is a {magic_type} image but the selected '
                           f'SLOT(s) are {chip_type}. Programming blocked.')
        return True, ''
        
    def iniBrowseAPROM(self):
        filename = ""
        # Fix for crash in X on Ubuntu 14.04
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(filter = "bin(*.bin)")
        if filename != "":
            self.lineEdit_ap.setText(filename)
            self.APROM_file = []
            self.read_APROM_file()
            ok, msg = self.validate_aprom_file()
            if not ok:
                QMessageBox.warning(None, 'Warning', msg)
                self.clear_aprom_file()
        else:
            self.label_file_size.setText("APROM File Size: 00000000 Bytes")
            self.label_file_checksum.setText("APROM File Checksum: 0xFFFF")

    def clear_aprom_file(self):
        self.lineEdit_ap.setText("")
        self.APROM_file = []
        self.APROM_size = 0
        self.APROM_Checksum = 0x0000
        self.APROM_crc32_Checksum = 0x00000000
        self.label_file_size.setText("APROM File Size: 00000000 Bytes")
        self.label_file_checksum.setText("APROM File Checksum: 0xFFFF")

    def validate_aprom_file(self):
        filename = self.lineEdit_ap.text()
        if not filename:
            return False, 'Please select APROM file!'
        if not os.path.isfile(filename):
            return False, 'APROM file does not exist!'
        if os.path.splitext(filename)[1].lower() != '.bin':
            return False, 'APROM file must be a .bin file!'
        try:
            size = os.path.getsize(filename)
        except OSError as e:
            return False, f'Cannot read APROM file: {e}'
        if size != offline_rules.APROM_SIZE:
            return False, ('APROM file must be exactly 0x%X bytes (got 0x%X)!'
                           % (offline_rules.APROM_SIZE, size))
        if self.aprom_magic_type() is None:
            return False, ('APROM magic number at 0x%X is not a valid '
                           'NUC1263/NUC1264 image!' % APROM_MAGIC_OFFSET)
        return True, ''
            
    def iniBrowseSPD(self):
        filename = ""
        # Fix for crash in X on Ubuntu 14.04
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(filter = "spd(*.spd)")
        if filename != "":
            if self.read_SPD_file(filename):
                self.spd_path = filename
                self.spd_file_get()
                
    def iniBrowseSaveRead(self):
        filename = ""
        # Fix for crash in X on Ubuntu 14.04
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(filter = "bin(*.bin)")
        if filename != "":
            self.lineEdit_rd.setText(filename)
            self.read_file = []
            
    def read_SPD_file(self, filename):
        ok, msg, values = offline_rules.load_spd(filename)
        if not ok:
            QMessageBox.warning(None, 'Warning', msg)
            return False
        self.spd_table_f_value = values
        return True
        
    def read_APROM_file(self):
        filename = self.lineEdit_ap.text()
        try:
            f = open(filename, 'rb')            
            self.APROM_Checksum = 0
            self.APROM_crc32_Checksum = 0
            while True:
                x=f.read(1)
                if not x:
                    break
                temp=struct.unpack('B',x) 
                self.APROM_file.append(temp[0])
                self.APROM_Checksum=self.APROM_Checksum + temp[0]
            f.close()
            self.APROM_Checksum = self.APROM_Checksum & 0xFFFF
            self.APROM_size = len(self.APROM_file)
            import zlib
            f = open(filename, 'rb') 
            while True:
                s = f.read(65536)
                if not s:
                    break
                self.APROM_crc32_Checksum = zlib.crc32(s, self.APROM_crc32_Checksum)
            f.close()
            self.APROM_crc32_Checksum = self.APROM_crc32_Checksum & 0xFFFFFFFF 
            self.label_file_size.setText("APROM File Size: " + str(self.APROM_size) + " Bytes")
            self.label_file_checksum.setText("APROM File Checksum: " + hex(self.APROM_Checksum))
        except Exception as e:
            print(f"An error occurred: {e}")
            print("APROM can not read or not exist!")
            self.APROM_size = 0
            self.APROM_Checksum = 0x0000
            self.APROM_crc32_Checksum = 0x00000000
            self.label_file_size.setText("APROM File Size: " + str(self.APROM_size) + " Bytes")
            self.label_file_checksum.setText("APROM File Checksum: " + hex(self.APROM_Checksum))  
        
    def show_spd_detail(self):
        if self.is_working:
            QMessageBox.warning(None, 'Warning', 'Please wait until the current operation finishes!')
            return
        dlg = Dialog_Spd_Detail(self.spd_table_w_value, self)
        dlg.exec()
        values = dlg.values()
        if values != self.spd_table_w_value:
            self.spd_table_w_value = values
            self.getConfig()
            
    def show_offline(self):
        if self.is_working:
            QMessageBox.warning(None, 'Warning', 'Please wait until the current operation finishes!')
            return
        if not self.check_connect_board():
            QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            return
        dlg = Dialog_Offline(self, self)
        dlg.exec()
        
    def offline_flash_check(self, aprom_len):
        if not self.connect_flag:
            return False, 'Control Board Not Connect!', 0
        return offline_rules.check_dataflash(self.config[0], self.config[1], self.nvm_size, aprom_len)
        
    def start_offline_write(self, aprom, spd, dlg):
        if self.is_working or self._cooldown or self.reconnect_required:
            return False
        self.text_browser.clear()
        if not self.check_connect_board():
            QMessageBox.warning(None, 'Warning', 'Control Board Not Connect!')
            return False
        ok, msg, base = self.offline_flash_check(len(aprom))
        if not ok:
            QMessageBox.warning(None, 'Warning', msg)
            return False
        if not aprom and not spd:
            QMessageBox.warning(None, 'Warning', 'Please select APROM or SPD file!')
            return False
        if aprom:
            ok, msg, chip = offline_rules.check_aprom(aprom)
            if not ok:
                QMessageBox.warning(None, 'Warning', msg)
                return False
        if spd and len(spd) != offline_rules.SPD_SIZE:
            QMessageBox.warning(None, 'Warning', 'SPD must be exactly %d bytes!' % offline_rules.SPD_SIZE)
            return False
        
        self.worker = Worker(self)
        self.worker.offline_aprom = list(aprom)
        self.worker.offline_spd = list(spd)
        
        def connect_dialog(worker):
            worker.update_progress_signal.connect(dlg.update_progress)
            worker.finished.connect(dlg.worker_done)
            worker.error.connect(dlg.worker_error)
            
        self.setup_worker_thread(self.worker.write_aprom_offline, setup = connect_dialog)
        return True
        
    def update_main_data(self, config):
        self.spd_table_w_value = list(config)      

    def verify_file(self, ret):
        for i in range(0, 5): 
            if (((ret >> (8 * i)) & 0xFF) == 0x1): 
                self.verify[i] = False
                
    def closeEvent(self, event):
        # Closing during an operation (especially offline Data Flash programming) leaves
        # incomplete data, so ask for confirmation first.
        if self.is_working:
            event.ignore()
            QMessageBox.warning(None, 'Warning',
                'An operation is still running. Wait for its thread to finish before closing.')
            return

        # Stop any running worker thread so it does not keep the process alive.
        try:
            thread = getattr(self, 'thread', None)
            if thread is not None and thread.isRunning():
                event.ignore()
                return
        except Exception:
            pass

        # Release the USB/HID handle so the driver resources are freed.
        try:
            self.USB_dev_io.USB_close()
        except Exception:
            pass

        # Restore stdout so no further prints are emitted to the dying Qt object.
        try:
            sys.stdout = self._original_stdout
        except Exception:
            pass

        event.accept()
        # Ensure the process really terminates (avoid unkillable residual process).
        os._exit(0)

    def normalOutputWritten(self, text):
        self.text_browser.insertPlainText(text)
        self.text_browser.moveCursor(QTextCursor.End)
        
    @staticmethod
    def abs_path(path):
        return os.path.abspath(path) if path else ''

    def Save_Setting(self):
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(filter = "config(*.cfg)")
        if not filename:
            return
        #idx = max(0, min(len(I2C_CLOCK_TABLE) - 1, self.comboBox.currentIndex()))
        parser = ConfigParser(interpolation=None)
        parser['General'] = {'version': str(SETTING_VERSION)}
        parser['Connection'] = {'i2c_clock': str(self.get_i2c_clock() // 1000)}
        parser['SPD'] = {
            'file': self.abs_path(self.spd_path),
            'slots': str(self.slot_mask('checkBox_slot_')),
        }
        parser['APROM'] = {
            'file': self.abs_path(self.lineEdit_ap.text()),
            'slots': str(self.slot_mask('checkBox2_slot_')),
        }
        parser['Offline'] = {
            'aprom_file': self.abs_path(self.offline_ap_path),
            'spd_file': self.abs_path(self.offline_spd_path),
        }
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                parser.write(f)
        except OSError as e:
            QMessageBox.warning(None, 'Error', f'Failed to save setting file:\n{e}')
            
    def Load_Setting(self):
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(filter = "config(*.cfg)")
        if not filename:
            return
        # Parse and validate everything first so a bad file leaves the UI untouched.
        parser = ConfigParser(interpolation=None)
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                parser.read_file(f)
            version = parser.getint('General', 'version')
            spd_slots = parser.getint('SPD', 'slots', fallback=0)
            ap_slots = parser.getint('APROM', 'slots', fallback=0)
            clock_khz = parser.getint('Connection', 'i2c_clock', fallback=0)
        except (UnicodeDecodeError, ValueError, configparser.Error, OSError) as e:
            QMessageBox.warning(None, 'Error', f'Failed to load setting file:\n{e}')
            return
        if version != SETTING_VERSION:
            QMessageBox.warning(None, 'Error',
                f'Unsupported setting file version {version} (expected {SETTING_VERSION}).')
            return
        if not (0 <= spd_slots <= 0x1F and 0 <= ap_slots <= 0x1F):
            QMessageBox.warning(None, 'Error', 'Invalid setting file: slots value is out of range.')
            return

        # SPD file
        spd_path = parser.get('SPD', 'file', fallback='')
        if spd_path:
            if self.read_SPD_file(spd_path):
                self.spd_path = spd_path
                self.spd_file_get()
        else:
            self.spd_path = ''

        # APROM file
        ap_path = parser.get('APROM', 'file', fallback='')
        if ap_path:
            self.lineEdit_ap.setText(ap_path)
            self.APROM_file = []
            self.read_APROM_file()
            ok, msg = self.validate_aprom_file()
            if not ok:
                QMessageBox.warning(None, 'Warning', msg)
                self.clear_aprom_file()
        else:
            self.clear_aprom_file()

        # Slot selection (limited to slots currently available; none while disconnected)
        self.apply_slot_mask('checkBox_slot_', spd_slots, self.h_state)
        self.apply_slot_mask('checkBox2_slot_', ap_slots, self.a_state)

        # I2C clock is applied on the next connect; ignore it while connected.
        clock = clock_khz * 1000
        if not self.connect_flag and clock in I2C_CLOCK_TABLE:
            #self.comboBox.setCurrentIndex(I2C_CLOCK_TABLE.index(clock))
            self.set_i2c_clock(clock)

        # Offline window files are validated when that window is opened.
        self.offline_ap_path = parser.get('Offline', 'aprom_file', fallback='')
        self.offline_spd_path = parser.get('Offline', 'spd_file', fallback='')
                
    @Slot()       
    def update_progress(self, percent, text):
        self.label_progress_state.setText("Progress: " + text)
        self.progressBar.setValue(percent)
        
    def update_table(self, index, value):
        self.spd_table_w_value[index] = value & 0xFF
        
    def check_connect_board(self):
        if self.reconnect_required:
            return False
        try:
            self.connect_flag = self.lib.ISP_Connect(byref(self.io_handle_t), 2000)
            if self.io_handle_t.bResendFlag:
                self.connect_flag = False
        except BoardBusy:
            # another thread is mid-transaction: not a disconnect, just refuse this request
            return False
        if not self.connect_flag and self.board_ui_on:
            self.reconnect_required = True
            # May run in a worker thread: the signal is delivered in the GUI thread.
            self.board_lost.emit()
        return self.connect_flag

    def refresh_slot_info(self, bsel, bext):
        selected_mask = bsel | (bext << 4)
        try:
            result = Worker(self).scan_board()
        except Exception as exc:
            print(f'SLOT metadata refresh failed: {exc}')
            result = {'ok': False}
        if result.get('ok'):
            result['selected_mask'] = selected_mask
            self.on_scan_done(result)
            return True
        snapshot = self.get_stable_boot(0x0F, 0x01, attempts=4, stable_samples=1)
        if snapshot is not None:
            self.refresh_slot_boot_ui(snapshot, selected_mask)
            return True
        self.refresh_slot_boot_ui(
            {'num': 0, 'num_ext': 0, 'states': (None, None, None, None, None)}, 0
        )
        return False

    @Slot()
    def on_board_lost(self):
        if self.board_ui_on and not self.connect_flag:
            # Render only: do not close HID concurrently with an active worker.
            self.reconnect_required = True
            self.label_connect.setText('Status: <font color="red">Reconnect required<font>')
            if not self.is_working:
                self.set_all_button(True)
        
    def check_connect_slot(self, bsel, bext):
        if not (bsel or bext):
            return False
        snapshot = self.get_stable_boot(bsel, bext, attempts=4, stable_samples=1)
        if snapshot is None:
            return False
        for i, state in enumerate(snapshot['states']):
            selected = bool((bsel & (1 << i)) if i < 4 else (bext & 0x01))
            if selected and state not in (BOOT_APROM, BOOT_LDROM):
                return False
        return True
        
    def jump_and_wait(self, bsel, bext, boot_select, timeout=30.0, settle=1.0):
        if not (bsel or bext):
            return False
        t0 = time.monotonic()
        jump_confirmed = self.lib.Jump_Code(pointer(self.io_handle_t), bsel, bext, boot_select)
        if self.io_handle_t.bResendFlag:
            self.reconnect_required = True
            return False
        if not jump_confirmed:
            print('Jump ACK did not confirm the requested boot state; polling without resending Jump.')

        while time.monotonic() - t0 < timeout:
            snapshot = self.get_stable_boot(bsel, bext, attempts=1, stable_samples=1)
            if self.io_handle_t.bResendFlag:
                self.reconnect_required = True
                return False
            if snapshot is not None:
                states_match = True
                for i, state in enumerate(snapshot['states']):
                    selected = bool((bsel & (1 << i)) if i < 4 else (bext & 0x01))
                    if selected and state != boot_select:
                        states_match = False
                        break
                if states_match:
                    # Allow extra LDROM startup time before erase/first write.
                    # Keep this delay on the host, outside the FW USB command.
                    time.sleep(max(settle, 3.0) if boot_select == BOOT_LDROM else settle)
                    return True
            time.sleep(0.5)
        return False

    def get_boot(self, bsel, bext, Num, Num_ext):
        # The DLL's I2CCMD_TIMEOUT (5 s) is passed directly to the HID read callback.
        return self.lib.Get_Boot(pointer(self.io_handle_t), bsel, bext, byref(Num), byref(Num_ext)) & 0xFFFFFFFFFF

    def get_stable_boot(self, bsel=0x0F, bext=0x01, attempts=8, stable_samples=2):
        previous = None
        stable_count = 0
        for _ in range(attempts):
            num = c_ubyte(0)
            num_ext = c_ubyte(0)
            boot = self.get_boot(bsel, bext, num, num_ext)
            if self.io_handle_t.bResendFlag:
                self.reconnect_required = True
                return None

            states = [None] * 5
            valid = True
            for i in range(4):
                if bsel & (1 << i) and num.value & (1 << i):
                    state = (boot >> (8 * i)) & 0xFF
                    if state not in (BOOT_APROM, BOOT_LDROM, BOOT_HUB_ONLY):
                        valid = False
                        break
                    states[i] = state
            if valid and (bext & 0x01) and (num_ext.value & 0x01):
                state = (boot >> 32) & 0xFF
                if state not in (BOOT_APROM, BOOT_LDROM, BOOT_HUB_ONLY):
                    valid = False
                else:
                    states[4] = state
            if not valid:
                previous = None
                stable_count = 0
                time.sleep(0.2)
                continue

            current = (num.value & bsel, num_ext.value & bext, tuple(states))
            if current == previous:
                stable_count += 1
            else:
                previous = current
                stable_count = 1
            if stable_count >= stable_samples:
                return {
                    'boot': boot,
                    'num': current[0],
                    'num_ext': current[1],
                    'states': current[2],
                }
            time.sleep(0.2)
        return None
        
    def check_connect_boot(self, bsel, bext, boot):
        snapshot = self.get_stable_boot(bsel, bext, attempts=3, stable_samples=1)
        if snapshot is None:
            return False
        for i, state in enumerate(snapshot['states']):
            selected = bool((bsel & (1 << i)) if i < 4 else (bext & 0x01))
            if selected and state != boot:
                return False
        return True

    def _fit_tab_height(self, index):
        for i in range(self.main_tab.count()):
            page = self.main_tab.widget(i)
            pol = page.sizePolicy()
            pol.setVerticalPolicy(QSizePolicy.Policy.Preferred if i == index
                                else QSizePolicy.Policy.Ignored)
            page.setSizePolicy(pol)

        is_aprom = (self.main_tab.widget(index) is self.tab_aprom)
        self.verticalLayout_2.setStretch(1, 0 if is_aprom else 1)
        self.verticalLayout_2.setStretch(2, 1)

        self.main_tab.updateGeometry()

    def _fit_stack_height(self, tabs, index):
        for i in range(tabs.count()):
            page = tabs.widget(i)
            pol = page.sizePolicy()
            pol.setVerticalPolicy(QSizePolicy.Policy.Preferred if i == index
                                else QSizePolicy.Policy.Ignored)
            page.setSizePolicy(pol)
        tabs.updateGeometry()
        
    def set_all_button(self, state):
        allow_connect = state and not self.is_working and not self._cooldown
        state = allow_connect and not self.reconnect_required
        # Disabling the focused widget moves the focus, which can auto-scroll the outer scroll
        # area: restore the scroll position once the focus change has been handled.
        sb = self.scrollArea.verticalScrollBar()
        pos = sb.value()
        QtCore.QTimer.singleShot(0, lambda: sb.setValue(pos))
        self.btn_connect.setEnabled(allow_connect)
        self.btn_program_ap.setEnabled(state)
        self.btn_program_spd.setEnabled(state)
        self.btn_spd.setEnabled(state)
        self.btn_export.setEnabled(state)
        self.menubar.setEnabled(state)
        
        if (state == True):
            self.refresh_slot_enable()
        else:
            self.checkBox_slot_1.setEnabled(False)
            self.checkBox_slot_2.setEnabled(False)
            self.checkBox_slot_3.setEnabled(False) 
            self.checkBox_slot_4.setEnabled(False)
            self.checkBox_slot_0.setEnabled(False)
            self.checkBox_slot_all.setEnabled(False) 
            self.checkBox2_slot_1.setEnabled(False)
            self.checkBox2_slot_2.setEnabled(False)
            self.checkBox2_slot_3.setEnabled(False)
            self.checkBox2_slot_4.setEnabled(False)
            self.checkBox2_slot_0.setEnabled(False)
            self.checkBox2_slot_all.setEnabled(False)
            self.radioButton_slot_1.setEnabled(False)
            self.radioButton_slot_2.setEnabled(False)
            self.radioButton_slot_3.setEnabled(False)
            self.radioButton_slot_4.setEnabled(False)
            self.radioButton_slot_0.setEnabled(False)
            self.menubar.setEnabled(False)
            
    def on_worker_deleted(self):
        self.worker = None   
        
    def handle_error(self, message):
        self._worker_failed = True
        self.reconnect_required = True
        self.next_worker_function = None
        message += '\n\nOperation stopped. Disconnect and reconnect before further USB operations.'
        self.label_connect.setText('Status: <font color="red">Reconnect required<font>')
        if self.is_working:
            self._pending_error = message
            return
        self.start_cooldown()
        QMessageBox.warning(None, 'Error', message)

    def start_cooldown(self, ms=3000):
        # Keep every control disabled for a short time after a result window was closed, so a
        # click made right after dismissing it cannot reach a board that is still settling.
        self._cooldown = True
        self.set_all_button(False)
        QtCore.QTimer.singleShot(ms, self.end_cooldown)

    def end_cooldown(self):
        self._cooldown = False
        if not self.is_working:
            self.set_all_button(True)
        
    def showVersion(self):
        reply = QMessageBox.information(None, 'Version', ' NuDIMM_Gang Version: ' + version_number_major + '.' + version_number_minor + '\n')
    
    def showUM(self):         
        manual_path = os.path.join(".", "UM_NuDIMM-Gang.pdf")
        open_new(manual_path)
        
    def spd_file_get(self):
        self.spd_table_w_value = list(self.spd_table_f_value)
        self.getConfig()
        
    def update_list(self):
        #used byte: 2 ~ 7, 24 ~ 28, 30 ~ 37, (38 ~ 47), 192, 194 ~ 213, 234 ~ 235, 512 ~ 550, 552 ~ 553 
        if self.getValue(2) == 0x12: self.label_sdram_0.setText("DDR5 SDRAM");
        elif self.getValue(2) == 0x14: self.label_sdram_0.setText("DDR5 NVDIMM-P");
        else: self.label_sdram_0.setText("Unknown or not support");
        self.label_sdram_1.setText(dimm_type[min(11, self.getBits(3, 0, 4))]);
        if self.getBits(4, 0, 5) == 0: self.label_sdram_2.setText("No Defined");
        else: self.label_sdram_2.setText(f'{4 * min(8, self.getBits(4, 0, 5))} GB');
        self.label_sdram_3.setText(f'{min(8, 1 + self.getBits(234, 3, 3))} Ranks');
        module_speed_len = len(module_speed)
        for i in range(module_speed_len):
            if (self.getValue(24) == module_speed[i][1] and self.getValue(25) == module_speed[i][2] and self.getValue(26) == module_speed[i][3]
                and self.getValue(27) == module_speed[i][4] and self.getValue(28) == module_speed[i][5]):
                self.label_sdram_4.setText(f'{module_speed[i][0]} MHz');
                break
        t = 2 ** min(3, self.getBits(235, 5, 3))
        t2 = 4 * min(2, self.getBits(235, 3, 2)) + 8 * (2 ** min(3, self.getBits(235, 0, 3)))
        self.label_sdram_5.setText(f'{t} ch, {t * t2} bit');
        self.label_sdram_6.setText("1.1V/1.1V/1.8V");
        t = 4 * (2 ** min(3, self.getBits(6, 5, 3)))
        self.label_sdram_7.setText(f'{int(4 * min(8, self.getBits(4, 0, 5)) / t)} Gb');
        self.label_sdram_8.setText(f'{t} bit');
        self.label_sdram_9.setText(f'{2 ** min(2, self.getBits(7, 0, 2))} banks, {2 ** min(3, self.getBits(7, 5, 3))} groups');
        self.label_sdram_10.setText(f'{min(2, self.getBits(5, 0, 2)) + 16}');
        self.label_sdram_11.setText(f'{self.getBits(5, 5, 1) + 10}');
        clstr = ""
        for i in range(0, 40):
            t, t2  = divmod(i, 8)
            if self.getBits(24 + t, t2, 1) == 1: clstr = clstr + f'{i * 2 + 20}' + " ";
        self.label_clk_0.setText(clstr);
        self.label_clk_1.setText(f'{self.getValue(31) * 256 + self.getValue(30)}');
        self.label_clk_2.setText(f'{self.getValue(33) * 256 + self.getValue(32)}');
        self.label_clk_3.setText(f'{self.getValue(35) * 256 + self.getValue(34)}');
        self.label_clk_4.setText(f'{self.getValue(37) * 256 + self.getValue(36)}');
        self.label_manufac_0.setText(hex(self.calculate_CRC()))
        t = self.getValue(517) * 256 * 256 * 256 + self.getValue(518) * 256 * 256 + self.getValue(519) * 256 + self.getValue(520)
        self.label_manufac_1.setText(hex(t))
        pstr = ""
        for ti in range (0,30):
            pstr = pstr + chr(self.getValue(521 + ti))
        self.label_manufac_2.setText(pstr)
        self.label_manufac_3.setText(hex(self.getValue(553) * 256 + self.getValue(552)))
        self.label_manufac_4.setText(hex(self.getValue(513) * 256 + self.getValue(512)))
        self.label_manufac_5.setText(hex(self.getValue(514)))
        try:
            t = int(format(self.getValue(515), 'x'))
            t2 = int(format(self.getValue(516), 'x'))
        except Exception as e:
            t = 0
            t2 = 0
        self.label_manufac_6.setText(f'{t}{t2}')
        self.label_specific_0.setText(f'{self.getBits(192, 4, 4)}.{self.getBits(192, 0 ,4)}')
        self.label_specific_1.setText(hex(self.getValue(195) * 256 + self.getValue(194)))
        self.label_specific_2.setText(f'{self.getBits(197, 4, 4)}.{self.getBits(197, 0, 4)}')
        if self.getBits(196, 0, 4) == 0: self.label_specific_3.setText("SPD5118")
        elif self.getBits(196, 0, 4) == 1: self.label_specific_3.setText("ESPD5216")
        self.label_specific_4.setText(hex(self.getValue(199) * 256 + self.getValue(198)))
        self.label_specific_5.setText(f'{self.getBits(201, 4, 4)}.{self.getBits(201, 0, 4)}')
        self.label_specific_6.setText(pmic[min(6, self.getBits(200, 0, 4))])
        self.label_specific_7.setText(hex(self.getValue(203) * 256 + self.getValue(202)))
        self.label_specific_8.setText(f'{self.getBits(205, 4, 4)}.{self.getBits(205, 0, 4)}')
        self.label_specific_9.setText(pmic[min(6, self.getBits(204, 0, 4))])
        self.label_specific_10.setText(hex(self.getValue(207) * 256 + self.getValue(206)))
        self.label_specific_11.setText(f'{self.getBits(209, 4, 4)}.{self.getBits(209, 0, 4)}')
        self.label_specific_12.setText(pmic[min(6, self.getBits(208, 0, 4))])
        self.label_specific_13.setText(hex(self.getValue(211) * 256 + self.getValue(210)))
        self.label_specific_14.setText(f'{self.getBits(213, 4, 4)}.{self.getBits(213, 0, 4)}')
        self.label_specific_15.setText(ts5[min(3, self.getBits(212, 0, 4))])
  
    def getConfig(self):
        #used byte: 2 ~ 7, 24 ~ 28, 30 ~ 37, (38 ~ 47), 192, 194 ~ 213, 234 ~ 235, 512 ~ 550, 551 ~ 553 
        #byte_2
        if self.getValue(2) == 0x12: self.comboBox_sdram_0.setCurrentIndex(0)
        if self.getValue(2) == 0x14: self.comboBox_sdram_0.setCurrentIndex(1)
        #byte_3
        if self.getBits(3, 7, 1) == 0: self.comboBox_sdram_1.setCurrentIndex(0)
        if self.getBits(3, 4, 4) == 0b1001: self.comboBox_sdram_1.setCurrentIndex(1)
        if self.getBits(3, 4, 4) == 0b1010: self.comboBox_sdram_1.setCurrentIndex(2)
        t = self.getBits(3, 0, 4)
        self.comboBox_sdram_2.setCurrentIndex(t - 1 if t <= 8 else t - 2)
        #byte_4
        self.comboBox_sdram_3.setCurrentIndex(self.getBits(4, 5, 3))
        self.comboBox_sdram_4.setCurrentIndex(self.getBits(4, 0, 5))
        #byte_5
        self.comboBox_sdram_5.setCurrentIndex(self.getBits(5, 5, 1) * 3 + self.getBits(5, 0, 2))
        #byte_6
        self.comboBox_sdram_6.setCurrentIndex(self.getBits(6, 5, 3))
        #byte_7
        self.comboBox_sdram_7.setCurrentIndex(self.getBits(7, 5, 3))
        self.comboBox_sdram_8.setCurrentIndex(self.getBits(7, 0, 2))
        #byte_24 ~ byte_28
        #self.spinBox_24.setValue(self.getValue(24))
        #self.spinBox_25.setValue(self.getValue(25))
        #self.spinBox_26.setValue(self.getValue(26))
        #self.spinBox_27.setValue(self.getValue(27))
        #self.spinBox_28.setValue(self.getValue(28))
        for i in range(0, 40):
            row, column  = divmod(i, 8)
            getattr(self, f'checkBox_cl_{i}').setChecked(self.getBits(24 + row, column, 1))
        #byte_30 ~ byte_53
        self.spinBox_clk_0.setValue(self.getValue(31) * 256 + self.getValue(30))
        self.spinBox_clk_1.setValue(self.getValue(33) * 256 + self.getValue(32))
        self.spinBox_clk_2.setValue(self.getValue(35) * 256 + self.getValue(34))
        self.spinBox_clk_3.setValue(self.getValue(37) * 256 + self.getValue(36))
        self.spinBox_clk_4.setValue(self.getValue(39) * 256 + self.getValue(38))
        self.spinBox_clk_5.setValue(self.getValue(41) * 256 + self.getValue(40))
        self.spinBox_clk_6.setValue(self.getValue(43) * 256 + self.getValue(42))
        self.spinBox_clk_7.setValue(self.getValue(45) * 256 + self.getValue(44))
        self.spinBox_clk_8.setValue(self.getValue(47) * 256 + self.getValue(46))
        #byte_192
        self.lineEdit_ms_0.setValue(self.getBits(192, 4, 4), self.getBits(192, 0 ,4))
        #byte_194 ~ byte_197
        self.lineEdit_ms_1.setValue(self.getValue(195) * 256 + self.getValue(194))
        self.checkBox_ms_0.setChecked(self.getBits(196, 7, 1))
        self.comboBox_ms_0.setCurrentIndex(self.getBits(196, 0, 4))
        self.lineEdit_ms_2.setValue(self.getBits(197, 4, 4), self.getBits(197, 0 ,4))
        #byte_198 ~ byte_201
        self.lineEdit_ms_3.setValue(self.getValue(199) * 256 + self.getValue(198))
        self.checkBox_ms_1.setChecked(self.getBits(200, 7, 1))
        self.comboBox_ms_1.setCurrentIndex(self.getBits(200, 0, 4))
        self.lineEdit_ms_4.setValue(self.getBits(201, 4, 4), self.getBits(201, 0 ,4))
        #byte_202 ~ byte_205
        self.lineEdit_ms_5.setValue(self.getValue(203) * 256 + self.getValue(202))
        self.checkBox_ms_2.setChecked(self.getBits(204, 7, 1))
        self.comboBox_ms_2.setCurrentIndex(self.getBits(204, 0, 4))
        self.lineEdit_ms_6.setValue(self.getBits(205, 4, 4), self.getBits(205, 0 ,4))
        #byte_206 ~ byte_209
        self.lineEdit_ms_7.setValue(self.getValue(207) * 256 + self.getValue(206))
        self.checkBox_ms_3.setChecked(self.getBits(208, 7, 1))
        self.comboBox_ms_3.setCurrentIndex(self.getBits(208, 0, 4))
        self.lineEdit_ms_8.setValue(self.getBits(209, 4, 4), self.getBits(209, 0 ,4))
        #byte_210 ~ byte_213
        self.lineEdit_ms_9.setValue(self.getValue(211) * 256 + self.getValue(210))
        self.checkBox_ms_4.setChecked(self.getBits(212, 7, 1))
        self.checkBox_ms_5.setChecked(self.getBits(212, 6, 1))
        self.comboBox_ms_4.setCurrentIndex(self.getBits(212, 0, 4))
        self.lineEdit_ms_10.setValue(self.getBits(213, 4, 4), self.getBits(213, 0 ,4))
        #byte_234
        self.comboBox_mi_0.setCurrentIndex(self.getBits(234, 6, 1))
        self.spinBox_mi_0.setValue(self.getBits(234, 3, 3))
        #byte_235
        self.comboBox_mi_1.setCurrentIndex(self.getBits(235, 5, 3))
        self.comboBox_mi_2.setCurrentIndex(self.getBits(235, 3, 2))
        self.comboBox_mi_3.setCurrentIndex(self.getBits(235, 0, 3))
        #byte_512 ~ byte_554
        self.lineEdit_mi_0.setValue(self.getValue(513) * 256 + self.getValue(512))
        self.spinBox_mi_1.setValue(self.getValue(514))
        try:
            self.dateEdit_mi_0.setDate(get_first_day_of_week(2000 + int(format(self.getValue(515), 'x')), int(format(self.getValue(516), 'x'))))
        except:
            self.dateEdit_mi_0.setDate(QDate(2000,1,7))
        self.lineEdit_mi_1.setValue(self.getValue(517) * 256 * 256 * 256 + self.getValue(518) * 256 * 256 + self.getValue(519) * 256 + self.getValue(520))
        t = ""
        for ti in range (0,30):
            t = t + chr(self.getValue(521 + ti))
        self.lineEdit_mi_2.setText(t)
        self.spinBox_mi_2.setValue(self.getValue(551))
        self.lineEdit_mi_3.setValue(self.getValue(553) * 256 + self.getValue(552))
        
        self.update_list()
        
    def auto_config(self):  
        #byte_0
        self.updateValue(0, 0x30)
        #byte_1
        self.updateValue(1, 0x10)
        #byte_8 ~ byte_11
        self.updateZero(8, 12)
        #byte_12
        self.updateValue(12, 0x20)
        #byte_13
        self.updateValue(13, 0x02)
        #byte_14
        self.updateValue(14, 0x0)
        #byte_19
        self.updateValue(19, 0x0)
        #byte_20 ~ byte_23
        self.updateValue(20, 0x65)
        self.updateValue(21, 0x01)
        self.updateValue(22, 0xF2)
        self.updateValue(23, 0x03)
        #byte_48 ~ byte_53
        self.updateZero(48, 54)
        #byte_54 ~ byte_69
        self.updateZero(54, 70)
        #byte_70 ~ byte_72
        self.updateValue(70, 0x88)
        self.updateValue(71, 0x13)
        self.updateValue(72, 0x08)
        #byte_73 ~ byte_75
        self.updateValue(73, 0x88)
        self.updateValue(74, 0x13)
        self.updateValue(75, 0x08)
        #byte_76 ~ byte_78
        self.updateValue(76, 0x20)
        self.updateValue(77, 0x4E)
        self.updateValue(78, 0x20)
        #byte_79 ~ byte_81
        self.updateValue(79, 0x10)
        self.updateValue(80, 0x27)
        self.updateValue(81, 0x10)
        #byte_82 ~ byte_84
        self.updateValue(82, 0xA4)
        self.updateValue(83, 0x2C)
        self.updateValue(84, 0x20)
        #byte_85 ~ byte_87
        self.updateValue(85, 0x10)
        self.updateValue(86, 0x27)
        self.updateValue(87, 0x10)
        #byte_88 ~ byte_90
        self.updateValue(88, 0xC4)
        self.updateValue(89, 0x09)
        self.updateValue(90, 0x04)
        #byte_91 ~ byte_93
        self.updateValue(91, 0x4C)
        self.updateValue(92, 0x1D)
        self.updateValue(93, 0x0C)
        #byte_94 ~ byte_96
        #byte_97 ~ byte_99
        #byte_100 ~ byte_102
        self.updateZero(94, 103)
        #byte_193
        self.updateValue(193, 0x0)
        #byte_230
        self.updateValue(230, 0x11)
        #byte_231
        self.updateValue(231, 0x01)
        #byte_232
        self.updateValue(232, 0x0)
        #byte_233
        self.updateValue(233, 0x81)
        #byte_240 ~ byte_257
        self.updateZero(240, 258)
        #byte_554
        self.updateValue(554, 0xFF)
        #byte_555 ~ byte_639(pass)
        #byte_640 ~ byte_1023(pass)
        self.updateZero(555, 1024)
        
    def setConfig(self):
        all_ff = True
        for i in range(0, 1024):
            if self.spd_table_w_value[i] != 0xFF:
                all_ff = False
                break
        if all_ff == True:
            self.auto_config()
            # unmapped ranges: only initialised for a blank table, otherwise the
            # bytes loaded from file / edited in SPD Detail are kept as is
            self.updateZero(15, 19)
            self.updateValue(29, 0)
            self.updateZero(103, 192)
            self.updateZero(214, 230)
            self.updateZero(236, 240)
            self.updateZero(258, 510)
        #byte_2
        self.updateValue(2, 2 * self.comboBox_sdram_0.currentIndex() + 0x12)
        #byte_3
        if self.comboBox_sdram_1.currentIndex() == 0: self.updateBits(3, 4, 4, 0x0000)
        if self.comboBox_sdram_1.currentIndex() == 1: self.updateBits(3, 4, 4, 0b1001)
        if self.comboBox_sdram_1.currentIndex() == 2: self.updateBits(3, 4, 4, 0b1010)
        t = self.comboBox_sdram_2.currentIndex() + 1 if self.comboBox_sdram_2.currentIndex() < 8 else self.comboBox_sdram_2.currentIndex() + 2
        self.updateBits(3, 0, 4, t)
        #byte_4
        self.updateBits(4, 5, 3, self.comboBox_sdram_3.currentIndex())
        self.updateBits(4, 0, 5, self.comboBox_sdram_4.currentIndex())
        #byte_5
        self.updateBits(5, 5, 3, self.comboBox_sdram_5.currentIndex() // 3)
        self.updateBits(5, 0, 5, self.comboBox_sdram_5.currentIndex() % 3)
        #byte_6
        self.updateBits(6, 5, 3, self.comboBox_sdram_6.currentIndex())
        #byte_7
        self.updateBits(7, 5, 3, self.comboBox_sdram_7.currentIndex())
        self.updateBits(7, 3, 2, 0)
        self.updateBits(7, 0, 3, self.comboBox_sdram_8.currentIndex())
        #byte_24 ~ byte_28
        #self.updateValue(24, self.spinBox_24.value())
        #self.updateValue(25, self.spinBox_25.value())
        #self.updateValue(26, self.spinBox_26.value())
        #self.updateValue(27, self.spinBox_27.value())
        #self.updateValue(28, self.spinBox_28.value())
        for i in range(0, 40):
            row, column  = divmod(i, 8)
            self.updateBits(24 + row, column, 1, getattr(self, f'checkBox_cl_{i}').isChecked())
        #byte_30 ~ byte_47
        self.updateValue(30, self.spinBox_clk_0.value() % 256)
        self.updateValue(31, self.spinBox_clk_0.value() // 256)
        self.updateValue(32, self.spinBox_clk_1.value() % 256)
        self.updateValue(33, self.spinBox_clk_1.value() // 256)
        self.updateValue(34, self.spinBox_clk_2.value() % 256)
        self.updateValue(35, self.spinBox_clk_2.value() // 256)
        self.updateValue(36, self.spinBox_clk_3.value() % 256)
        self.updateValue(37, self.spinBox_clk_3.value() // 256)
        self.updateValue(38, self.spinBox_clk_4.value() % 256)
        self.updateValue(39, self.spinBox_clk_4.value() // 256)
        self.updateValue(40, self.spinBox_clk_5.value() % 256)
        self.updateValue(41, self.spinBox_clk_5.value() // 256)
        self.updateValue(42, self.spinBox_clk_6.value() % 256)
        self.updateValue(43, self.spinBox_clk_6.value() // 256)
        self.updateValue(44, self.spinBox_clk_7.value() % 256)
        self.updateValue(45, self.spinBox_clk_7.value() // 256)
        self.updateValue(46, self.spinBox_clk_8.value() % 256)
        self.updateValue(47, self.spinBox_clk_8.value() // 256)
        #byte_192
        self.updateBits(192, 4, 4, self.lineEdit_ms_0.value()[0])
        self.updateBits(192, 0, 4, self.lineEdit_ms_0.value()[1])
        #byte_194 ~ byte_197
        self.updateValue(194, self.lineEdit_ms_1.value() % 256)
        self.updateValue(195, self.lineEdit_ms_1.value() // 256)
        self.updateBits(196, 7, 1, self.checkBox_ms_0.isChecked())
        self.updateBits(196, 4, 3, 0)
        self.updateBits(196, 0, 4, self.comboBox_ms_0.currentIndex())
        self.updateBits(197, 4, 4, self.lineEdit_ms_2.value()[0])
        self.updateBits(197, 0, 4, self.lineEdit_ms_2.value()[1])
        #byte_198 ~ byte_201
        self.updateValue(198, self.lineEdit_ms_3.value() % 256)
        self.updateValue(199, self.lineEdit_ms_3.value() // 256)
        self.updateBits(200, 7, 1, self.checkBox_ms_1.isChecked())
        self.updateBits(200, 4, 3, 0)
        self.updateBits(200, 0, 4, self.comboBox_ms_1.currentIndex())
        self.updateBits(201, 4, 4, self.lineEdit_ms_4.value()[0])
        self.updateBits(201, 0, 4, self.lineEdit_ms_4.value()[1])
        #byte_202 ~ byte_205
        self.updateValue(202, self.lineEdit_ms_5.value() % 256)
        self.updateValue(203, self.lineEdit_ms_5.value() // 256)
        self.updateBits(204, 7, 1, self.checkBox_ms_2.isChecked())
        self.updateBits(204, 4, 3, 0)
        self.updateBits(204, 0, 4, self.comboBox_ms_2.currentIndex())
        self.updateBits(205, 4, 4, self.lineEdit_ms_6.value()[0])
        self.updateBits(205, 0, 4, self.lineEdit_ms_6.value()[1])
        #byte_206 ~ byte_209
        self.updateValue(206, self.lineEdit_ms_7.value() % 256)
        self.updateValue(207, self.lineEdit_ms_7.value() // 256)
        self.updateBits(208, 7, 1, self.checkBox_ms_3.isChecked())
        self.updateBits(208, 4, 3, 0)
        self.updateBits(208, 0, 4, self.comboBox_ms_3.currentIndex())
        self.updateBits(209, 4, 4, self.lineEdit_ms_8.value()[0])
        self.updateBits(209, 0, 4, self.lineEdit_ms_8.value()[1])
        #byte_210 ~ byte_213
        self.updateValue(210, self.lineEdit_ms_9.value() % 256)
        self.updateValue(211, self.lineEdit_ms_9.value() // 256)
        self.updateBits(212, 7, 1, self.checkBox_ms_4.isChecked())
        self.updateBits(212, 6, 1, self.checkBox_ms_5.isChecked())
        self.updateBits(212, 4, 2, 0)
        self.updateBits(212, 0, 4, self.comboBox_ms_4.currentIndex())
        self.updateBits(213, 4, 4, self.lineEdit_ms_10.value()[0])
        self.updateBits(213, 0, 4, self.lineEdit_ms_10.value()[1])
        #byte_234 
        self.updateBits(234, 7, 1, 0)
        self.updateBits(234, 6, 1, self.comboBox_mi_0.currentIndex())
        self.updateBits(234, 3, 3, self.spinBox_mi_0.value() - 1)
        self.updateBits(234, 0, 3, 0)
        #byte_235
        self.updateBits(235, 5, 3, self.comboBox_mi_1.currentIndex())
        self.updateBits(235, 3, 2, self.comboBox_mi_2.currentIndex())
        self.updateBits(235, 0, 3, self.comboBox_mi_3.currentIndex())
        #byte_510 ~ byte_511
        crc_16 = self.calculate_CRC()
        self.updateValue(510, crc_16 & 0xFF)
        self.updateValue(511, crc_16 >> 8)
        #byte_512 ~ byte_554
        self.updateValue(512, self.lineEdit_mi_0.value() % 256)
        self.updateValue(513, self.lineEdit_mi_0.value() // 256)
        self.updateValue(514, self.spinBox_mi_1.value())
        self.updateValue(515, int(f"0x{qdate_to_year_week(self.dateEdit_mi_0.date())[0] - 2000}", 16)) 
        self.updateValue(516, int(f"0x{qdate_to_year_week(self.dateEdit_mi_0.date())[1]}", 16))
        t = self.lineEdit_mi_1.value() % (256 * 256)
        self.updateValue(520, t % 256)
        self.updateValue(519, t // 256)
        t = self.lineEdit_mi_1.value() // (256 * 256)
        self.updateValue(518, t % 256)
        self.updateValue(517, t // 256)
        t = self.lineEdit_mi_2.text()
        for ti in range (0,30):
            if len(t) > 0:
                self.updateValue(521 + ti, ord(t[0]))
                t = t[1:]
            else:
                self.updateValue(521 + ti, 0x20)
        self.updateValue(551, self.spinBox_mi_2.value())
        self.updateValue(552, self.lineEdit_mi_3.value() % 256)
        self.updateValue(553, self.lineEdit_mi_3.value() // 256)
  
    def updateZero(self, num1, num2):
        for i in range(num1,num2):
            self.spd_table_w_value[i] = 0
     
    def updateValue(self, num, value):
        self.spd_table_w_value[num] = value
    
    def getValue(self, num):
        return self.spd_table_w_value[num]
        
    def updateBits(self, num, lsb, bits, value):
        _mask = (1 << bits) - 1 
        self.spd_table_w_value[num] &= ~(_mask << lsb)
        self.spd_table_w_value[num] |= ((value &_mask) << lsb)
        
    def getBits(self, num, lsb, bits):
        _mask = (1 << bits) - 1
        value = (self.spd_table_w_value[num] & (_mask << lsb)) >> lsb
        return value
        
    def calculate_CRC(self):
        crc = 0
        index = 0
        while (index <= 509):
            crc = crc ^ (self.spd_table_w_value[index] << 8)
            index = index + 1
            for i in range(0,8):
                if crc & 0x8000:
                    crc = (crc << 1) ^ 0x1021
                else:
                    crc = (crc << 1)
        return crc & 0xFFFF
            
class EmittingStream(QObject):
    textWritten = Signal(str)
    def write(self, text):
        self.textWritten.emit(str(text))
    def flush(self):
        pass

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)
    import iconQrc
    if getattr(sys, 'frozen', False):
        APP_MODE = True
        base_path = os.path.dirname(sys.executable)
        icon_path = os.path.join(base_path, 'image', 'NuTool.ico')
    else:
        APP_MODE = False
        icon_path = './image/NuTool.ico'
    app.setWindowIcon(QIcon(icon_path))
    myapp = Main_Ui()
    myapp.show()
    sys.exit(app.exec_())
