from PySide6 import QtGui
from PySide6.QtCore import Qt, QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator, QBrush, QColor
from PySide6.QtWidgets import QDialog, QStyledItemDelegate, QLineEdit, QTableWidgetItem, QHeaderView

from spd_detail_ui import Ui_Dialog_Spd_Detail

SPD_SIZE = 1024
COLUMNS = 16
ROWS = SPD_SIZE // COLUMNS
EDITED_BRUSH = QBrush(QColor(255, 235, 150))


class HexDelegate(QStyledItemDelegate):
    def createEditor(self, parent, option, index):
        editor = QLineEdit(parent)
        # 2-digit hex value with "0x" prefix
        regex = QRegularExpression("^0x[0-9A-Fa-f]{2}$")
        editor.setValidator(QRegularExpressionValidator(regex, editor))
        return editor

    def setEditorData(self, editor, index):
        text = index.model().data(index, Qt.EditRole)
        editor.setText(str(text))

    def setModelData(self, editor, model, index):
        model.setData(index, editor.text(), Qt.EditRole)


class Dialog_Spd_Detail(QDialog, Ui_Dialog_Spd_Detail):
    """One-page view/editor of the 1024-byte SPD table. Open with exec();
    read the edited table with values() after the dialog closes."""

    def __init__(self, values, parent=None):
        QDialog.__init__(self, parent)
        self.setupUi(self)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)

        self._original = [v & 0xFF for v in values][:SPD_SIZE]
        self._original += [0xFF] * (SPD_SIZE - len(self._original))
        self._values = list(self._original)

        table = self.tableWidget_spd
        table.setRowCount(ROWS)
        table.setColumnCount(COLUMNS)
        table.setHorizontalHeaderLabels([f'{c:X}' for c in range(COLUMNS)])
        table.setVerticalHeaderLabels([f'0x{r * COLUMNS:03X}' for r in range(ROWS)])
        table.setItemDelegate(HexDelegate(table))
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setDefaultSectionSize(22)
        font = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.FixedFont)
        table.setFont(font)

        self.btn_spd_revert.clicked.connect(self.revert)
        self.btn_spd_close.clicked.connect(self.accept)
        table.itemChanged.connect(self.on_item_changed)

        self.refill()

    def values(self):
        return list(self._values)

    def refill(self):
        table = self.tableWidget_spd
        table.blockSignals(True)
        for index, value in enumerate(self._values):
            row, col = divmod(index, COLUMNS)
            item = table.item(row, col)
            if item is None:
                item = QTableWidgetItem()
                item.setTextAlignment(Qt.AlignCenter)
                table.setItem(row, col, item)
            item.setText(f'0x{value:02X}')
            self.mark(item, value != self._original[index])
        table.blockSignals(False)
        self.update_info()

    def mark(self, item, edited):
        item.setBackground(EDITED_BRUSH if edited else QBrush())

    def on_item_changed(self, item):
        index = item.row() * COLUMNS + item.column()
        try:
            value = int(item.text(), 16)
            if not 0 <= value <= 0xFF:
                raise ValueError
        except ValueError:
            value = self._values[index]
        self._values[index] = value
        table = self.tableWidget_spd
        table.blockSignals(True)
        item.setText(f'0x{value:02X}')
        self.mark(item, value != self._original[index])
        table.blockSignals(False)
        self.update_info()

    def revert(self):
        self._values = list(self._original)
        self.refill()

    def update_info(self):
        edited = sum(1 for a, b in zip(self._values, self._original) if a != b)
        self.label_spd_info.setText(f'SPD ({SPD_SIZE} bytes), edited bytes: {edited}')
