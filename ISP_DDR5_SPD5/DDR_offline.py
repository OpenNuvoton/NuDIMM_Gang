from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox
from PySide6.QtCore import Qt, Slot

from offline_rules import APROM_SIZE, load_aprom, load_spd
from offline_ui import Ui_Dialog_Offline


class Dialog_Offline(QDialog, Ui_Dialog_Offline):
    """Offline mode setting: program an APROM image and/or SPD into the control board
    Data Flash (at least one of them). The I2C clock of offline mode is chosen on the
    device itself."""

    def __init__(self, main, parent=None):
        QDialog.__init__(self, parent)
        self.setupUi(self)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)

        self.main = main
        self.aprom = []
        self.aprom_chip = None
        self.spd = []
        self.busy = False

        self.btn_off_ap.clicked.connect(self.browse_aprom)
        self.btn_off_spd.clicked.connect(self.browse_spd)
        self.btn_off_write.clicked.connect(self.start_write)
        self.btn_off_close.clicked.connect(self.close)

        if self.main.offline_ap_path:
            self.set_aprom(self.main.offline_ap_path, quiet=True)
        if self.main.offline_spd_path:
            self.set_spd(self.main.offline_spd_path, quiet=True)

        self.update_flash_info()
        self.update_buttons()

    def update_flash_info(self):
        ok, msg, base = self.main.offline_flash_check(len(self.aprom) or (0 if self.spd else APROM_SIZE))
        if ok:
            self.label_off_flash_info.setText('Data Flash base: 0x%08X' % base)
        else:
            self.label_off_flash_info.setText('Data Flash: ' + msg)

    def update_buttons(self):
        self.btn_off_ap.setEnabled(not self.busy)
        self.btn_off_spd.setEnabled(not self.busy)
        self.btn_off_close.setEnabled(not self.busy)
        self.btn_off_write.setEnabled(not self.busy and (bool(self.aprom) or bool(self.spd)))

    def browse_aprom(self):
        filename, _ = QFileDialog.getOpenFileName(self, 'APROM', filter='bin(*.bin)')
        if filename:
            self.set_aprom(filename)

    def set_aprom(self, filename, quiet=False):
        ok, msg, data, chip = load_aprom(filename)
        if not ok:
            if not quiet:
                QMessageBox.warning(self, 'Warning', msg)
            return False
        self.aprom = data
        self.aprom_chip = chip
        self.main.offline_ap_path = filename
        self.lineEdit_off_ap.setText(filename)
        self.label_off_ap_status.setText('OK: %s image, %d bytes' % (chip, len(data)))
        self.update_flash_info()
        self.update_buttons()
        return True

    def browse_spd(self):
        filename, _ = QFileDialog.getOpenFileName(self, 'SPD', filter='spd(*.spd)')
        if filename:
            self.set_spd(filename)

    def set_spd(self, filename, quiet=False):
        ok, msg, values = load_spd(filename)
        if not ok:
            if not quiet:
                QMessageBox.warning(self, 'Warning', msg)
            return False
        self.spd = values
        self.main.offline_spd_path = filename
        self.lineEdit_off_spd.setText(filename)
        self.label_off_spd_status.setText('OK: %d bytes' % len(values))
        self.update_buttons()
        return True

    def set_busy(self, busy):
        self.busy = busy
        self.update_buttons()

    def start_write(self):
        if not self.aprom and not self.spd:
            QMessageBox.warning(self, 'Warning', 'Please select APROM or SPD file!')
            return
        if not self.aprom or not self.spd:
            missing = 'APROM' if not self.aprom else 'SPD'
            if QMessageBox.question(self, 'Offline',
                                    'No %s file selected. The %s area in the control board '
                                    'will be erased (blank).\nContinue?' % (missing, missing)
                                    ) != QMessageBox.StandardButton.Yes:
                return
        self.progressBar_off.setValue(0)
        self.label_off_progress.setText('Progress: Starting')
        self.set_busy(True)
        if not self.main.start_offline_write(self.aprom, self.spd, self):
            self.label_off_progress.setText('Progress: Idle')
            self.set_busy(False)

    @Slot(int, str)
    def update_progress(self, percent, text):
        self.progressBar_off.setValue(max(0, min(100, percent)))
        self.label_off_progress.setText('Progress: ' + text)

    @Slot()
    def worker_done(self):
        ok, msg = getattr(self.main, 'offline_result', (False, 'Unknown result'))
        self.set_busy(False)
        self.label_off_progress.setText('Progress: ' + ('Done' if ok else 'Failed'))
        if ok:
            self.progressBar_off.setValue(100)
            QMessageBox.information(self, 'Offline', msg)
        else:
            QMessageBox.warning(self, 'Offline', msg)

    @Slot(str)
    def worker_error(self, message):
        self.set_busy(False)
        self.label_off_progress.setText('Progress: Failed')

    def closeEvent(self, event):
        if self.busy:
            event.ignore()
        else:
            event.accept()

    def reject(self):
        if not self.busy:
            QDialog.reject(self)
