# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'spd_detail.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDialog, QHBoxLayout,
    QHeaderView, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_Dialog_Spd_Detail(object):
    def setupUi(self, Dialog_Spd_Detail):
        if not Dialog_Spd_Detail.objectName():
            Dialog_Spd_Detail.setObjectName(u"Dialog_Spd_Detail")
        Dialog_Spd_Detail.resize(980, 760)
        self.verticalLayout = QVBoxLayout(Dialog_Spd_Detail)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_spd_info = QLabel(Dialog_Spd_Detail)
        self.label_spd_info.setObjectName(u"label_spd_info")

        self.verticalLayout.addWidget(self.label_spd_info)

        self.tableWidget_spd = QTableWidget(Dialog_Spd_Detail)
        self.tableWidget_spd.setObjectName(u"tableWidget_spd")
        self.tableWidget_spd.setAlternatingRowColors(True)
        self.tableWidget_spd.setSelectionMode(QAbstractItemView.ExtendedSelection)

        self.verticalLayout.addWidget(self.tableWidget_spd)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_spd_revert = QPushButton(Dialog_Spd_Detail)
        self.btn_spd_revert.setObjectName(u"btn_spd_revert")

        self.horizontalLayout.addWidget(self.btn_spd_revert)

        self.btn_spd_close = QPushButton(Dialog_Spd_Detail)
        self.btn_spd_close.setObjectName(u"btn_spd_close")

        self.horizontalLayout.addWidget(self.btn_spd_close)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(Dialog_Spd_Detail)

        QMetaObject.connectSlotsByName(Dialog_Spd_Detail)
    # setupUi

    def retranslateUi(self, Dialog_Spd_Detail):
        Dialog_Spd_Detail.setWindowTitle(QCoreApplication.translate("Dialog_Spd_Detail", u"SPD Detail", None))
        self.label_spd_info.setText(QCoreApplication.translate("Dialog_Spd_Detail", u"SPD (1024 bytes)", None))
        self.btn_spd_revert.setText(QCoreApplication.translate("Dialog_Spd_Detail", u"Revert", None))
        self.btn_spd_close.setText(QCoreApplication.translate("Dialog_Spd_Detail", u"Close", None))
    # retranslateUi

