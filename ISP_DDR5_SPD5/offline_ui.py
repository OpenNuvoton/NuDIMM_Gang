# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'offline.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QProgressBar,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_Dialog_Offline(object):
    def setupUi(self, Dialog_Offline):
        if not Dialog_Offline.objectName():
            Dialog_Offline.setObjectName(u"Dialog_Offline")
        Dialog_Offline.resize(640, 400)
        self.verticalLayout = QVBoxLayout(Dialog_Offline)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox_off_ap = QGroupBox(Dialog_Offline)
        self.groupBox_off_ap.setObjectName(u"groupBox_off_ap")
        self.gridLayout_ap = QGridLayout(self.groupBox_off_ap)
        self.gridLayout_ap.setObjectName(u"gridLayout_ap")
        self.lineEdit_off_ap = QLineEdit(self.groupBox_off_ap)
        self.lineEdit_off_ap.setObjectName(u"lineEdit_off_ap")
        self.lineEdit_off_ap.setReadOnly(True)

        self.gridLayout_ap.addWidget(self.lineEdit_off_ap, 0, 0, 1, 1)

        self.btn_off_ap = QPushButton(self.groupBox_off_ap)
        self.btn_off_ap.setObjectName(u"btn_off_ap")

        self.gridLayout_ap.addWidget(self.btn_off_ap, 0, 1, 1, 1)

        self.label_off_ap_status = QLabel(self.groupBox_off_ap)
        self.label_off_ap_status.setObjectName(u"label_off_ap_status")

        self.gridLayout_ap.addWidget(self.label_off_ap_status, 1, 0, 1, 2)


        self.verticalLayout.addWidget(self.groupBox_off_ap)

        self.groupBox_off_spd = QGroupBox(Dialog_Offline)
        self.groupBox_off_spd.setObjectName(u"groupBox_off_spd")
        self.gridLayout_spd = QGridLayout(self.groupBox_off_spd)
        self.gridLayout_spd.setObjectName(u"gridLayout_spd")
        self.lineEdit_off_spd = QLineEdit(self.groupBox_off_spd)
        self.lineEdit_off_spd.setObjectName(u"lineEdit_off_spd")
        self.lineEdit_off_spd.setReadOnly(True)

        self.gridLayout_spd.addWidget(self.lineEdit_off_spd, 0, 0, 1, 1)

        self.btn_off_spd = QPushButton(self.groupBox_off_spd)
        self.btn_off_spd.setObjectName(u"btn_off_spd")

        self.gridLayout_spd.addWidget(self.btn_off_spd, 0, 1, 1, 1)

        self.label_off_spd_status = QLabel(self.groupBox_off_spd)
        self.label_off_spd_status.setObjectName(u"label_off_spd_status")

        self.gridLayout_spd.addWidget(self.label_off_spd_status, 1, 0, 1, 2)


        self.verticalLayout.addWidget(self.groupBox_off_spd)

        self.label_off_flash_info = QLabel(Dialog_Offline)
        self.label_off_flash_info.setObjectName(u"label_off_flash_info")

        self.verticalLayout.addWidget(self.label_off_flash_info)

        self.label_off_note = QLabel(Dialog_Offline)
        self.label_off_note.setObjectName(u"label_off_note")
        self.label_off_note.setWordWrap(True)

        self.verticalLayout.addWidget(self.label_off_note)

        self.progressBar_off = QProgressBar(Dialog_Offline)
        self.progressBar_off.setObjectName(u"progressBar_off")
        self.progressBar_off.setValue(0)

        self.verticalLayout.addWidget(self.progressBar_off)

        self.label_off_progress = QLabel(Dialog_Offline)
        self.label_off_progress.setObjectName(u"label_off_progress")

        self.verticalLayout.addWidget(self.label_off_progress)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_off_write = QPushButton(Dialog_Offline)
        self.btn_off_write.setObjectName(u"btn_off_write")

        self.horizontalLayout.addWidget(self.btn_off_write)

        self.btn_off_close = QPushButton(Dialog_Offline)
        self.btn_off_close.setObjectName(u"btn_off_close")

        self.horizontalLayout.addWidget(self.btn_off_close)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(Dialog_Offline)

        QMetaObject.connectSlotsByName(Dialog_Offline)
    # setupUi

    def retranslateUi(self, Dialog_Offline):
        Dialog_Offline.setWindowTitle(QCoreApplication.translate("Dialog_Offline", u"Offline Mode Setting", None))
        self.groupBox_off_ap.setTitle(QCoreApplication.translate("Dialog_Offline", u"APROM File (.bin, 64 KB)", None))
        self.btn_off_ap.setText(QCoreApplication.translate("Dialog_Offline", u"Browse", None))
        self.label_off_ap_status.setText(QCoreApplication.translate("Dialog_Offline", u"No file selected", None))
        self.groupBox_off_spd.setTitle(QCoreApplication.translate("Dialog_Offline", u"SPD File (.spd, 1024 bytes)", None))
        self.btn_off_spd.setText(QCoreApplication.translate("Dialog_Offline", u"Browse", None))
        self.label_off_spd_status.setText(QCoreApplication.translate("Dialog_Offline", u"No file selected", None))
        self.label_off_flash_info.setText(QCoreApplication.translate("Dialog_Offline", u"Data Flash: -", None))
        self.label_off_note.setText(QCoreApplication.translate("Dialog_Offline", u"Offline I2C clock is set on the device (menu: I2C CLOCK). Default: 400 kHz", None))
        self.label_off_progress.setText(QCoreApplication.translate("Dialog_Offline", u"Progress: Idle", None))
        self.btn_off_write.setText(QCoreApplication.translate("Dialog_Offline", u"Write to Data Flash", None))
        self.btn_off_close.setText(QCoreApplication.translate("Dialog_Offline", u"Close", None))
    # retranslateUi

