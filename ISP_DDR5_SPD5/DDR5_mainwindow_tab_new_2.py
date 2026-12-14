# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DDR5_mainwindow_tab_new_2.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QDateTimeEdit, QFormLayout, QFrame, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QLayout,
    QLineEdit, QMainWindow, QMenu, QMenuBar,
    QProgressBar, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QSpacerItem, QSpinBox, QStatusBar,
    QTabWidget, QTextBrowser, QVBoxLayout, QWidget)

from custom_pyside6_class import (EightDigitHexLineEdit, HexLineEdit, TwoDigitHexSpinBox, VersionLineEdit)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1250, 1000)
        MainWindow.setMaximumSize(QSize(16777215, 16777215))
        MainWindow.setBaseSize(QSize(800, 800))
        self.actionLoad_Setting = QAction(MainWindow)
        self.actionLoad_Setting.setObjectName(u"actionLoad_Setting")
        self.actionLoad_Setting.setIconVisibleInMenu(True)
        self.actionSave_Setting = QAction(MainWindow)
        self.actionSave_Setting.setObjectName(u"actionSave_Setting")
        self.actionSave_Setting.setIconVisibleInMenu(True)
        self.actionOffline_Setting = QAction(MainWindow)
        self.actionOffline_Setting.setObjectName(u"actionOffline_Setting")
        self.actionExport_SPD_Information = QAction(MainWindow)
        self.actionExport_SPD_Information.setObjectName(u"actionExport_SPD_Information")
        self.actionImport_SPD_Information = QAction(MainWindow)
        self.actionImport_SPD_Information.setObjectName(u"actionImport_SPD_Information")
        self.actionShow_SPD_Information = QAction(MainWindow)
        self.actionShow_SPD_Information.setObjectName(u"actionShow_SPD_Information")
        self.actionSPD_Information_Setting = QAction(MainWindow)
        self.actionSPD_Information_Setting.setObjectName(u"actionSPD_Information_Setting")
        self.actionImport_SPD_file = QAction(MainWindow)
        self.actionImport_SPD_file.setObjectName(u"actionImport_SPD_file")
        self.actionExport_SPD_file = QAction(MainWindow)
        self.actionExport_SPD_file.setObjectName(u"actionExport_SPD_file")
        self.actionSimple = QAction(MainWindow)
        self.actionSimple.setObjectName(u"actionSimple")
        self.actionUser_Manual = QAction(MainWindow)
        self.actionUser_Manual.setObjectName(u"actionUser_Manual")
        self.actionVersion = QAction(MainWindow)
        self.actionVersion.setObjectName(u"actionVersion")
        self.actionExtend_Modes = QAction(MainWindow)
        self.actionExtend_Modes.setObjectName(u"actionExtend_Modes")
        self.actionExtend_Modes.setCheckable(True)
        self.actionExtend_Modes.setChecked(False)
        self.actionExtend_Modes.setIconVisibleInMenu(True)
        self.actionExtend_Mode = QAction(MainWindow)
        self.actionExtend_Mode.setObjectName(u"actionExtend_Mode")
        self.actionExtend_Mode.setCheckable(True)
        self.actionOffline_Mode_Setting = QAction(MainWindow)
        self.actionOffline_Mode_Setting.setObjectName(u"actionOffline_Mode_Setting")
        self.actionView_SPD_Detail = QAction(MainWindow)
        self.actionView_SPD_Detail.setObjectName(u"actionView_SPD_Detail")
        self.action100k = QAction(MainWindow)
        self.action100k.setObjectName(u"action100k")
        self.action100k.setCheckable(True)
        self.action200k = QAction(MainWindow)
        self.action200k.setObjectName(u"action200k")
        self.action200k.setCheckable(True)
        self.action400k = QAction(MainWindow)
        self.action400k.setObjectName(u"action400k")
        self.action400k.setCheckable(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setSpacing(2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(2, 2, 2, 2)
        self.scrollArea = QScrollArea(self.centralwidget)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setBaseSize(QSize(1000, 1000))
        self.scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 1244, 958))
        self.scrollAreaWidgetContents.setBaseSize(QSize(1000, 1000))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setSpacing(2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(2, 2, 2, 2)
        self.label_nuvoton = QLabel(self.scrollAreaWidgetContents)
        self.label_nuvoton.setObjectName(u"label_nuvoton")

        self.verticalLayout_2.addWidget(self.label_nuvoton)

        self.main_tab = QTabWidget(self.scrollAreaWidgetContents)
        self.main_tab.setObjectName(u"main_tab")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.main_tab.sizePolicy().hasHeightForWidth())
        self.main_tab.setSizePolicy(sizePolicy)
        self.main_tab.setMaximumSize(QSize(16777215, 16777215))
        self.main_tab.setBaseSize(QSize(0, 0))
        self.main_tab.setUsesScrollButtons(False)
        self.tab_spd = QWidget()
        self.tab_spd.setObjectName(u"tab_spd")
        self.verticalLayout_12 = QVBoxLayout(self.tab_spd)
        self.verticalLayout_12.setSpacing(2)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(4, 4, 4, 4)
        self.ExportSPD = QWidget(self.tab_spd)
        self.ExportSPD.setObjectName(u"ExportSPD")
        self.horizontalLayout_15 = QHBoxLayout(self.ExportSPD)
        self.horizontalLayout_15.setSpacing(2)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(-1, 2, -1, 2)
        self.spd_operation = QGroupBox(self.ExportSPD)
        self.spd_operation.setObjectName(u"spd_operation")
        self.spd_operation.setMinimumSize(QSize(0, 0))
        self.spd_operation.setStyleSheet(u"QGroupBox{ font-weight: bold; }")
        self.horizontalLayout_9 = QHBoxLayout(self.spd_operation)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(24, 4, 24, 4)
        self.btn_connect = QPushButton(self.spd_operation)
        self.btn_connect.setObjectName(u"btn_connect")
        self.btn_connect.setMinimumSize(QSize(160, 0))
        self.btn_connect.setMaximumSize(QSize(160, 16777215))
        self.btn_connect.setAutoFillBackground(False)
        self.btn_connect.setCheckable(False)
        self.btn_connect.setAutoDefault(False)
        self.btn_connect.setFlat(False)

        self.horizontalLayout_9.addWidget(self.btn_connect)

        self.label_connect = QLabel(self.spd_operation)
        self.label_connect.setObjectName(u"label_connect")
        self.label_connect.setMargin(0)
        self.label_connect.setIndent(4)

        self.horizontalLayout_9.addWidget(self.label_connect)

        self.horizontalLayout_9.setStretch(0, 1)
        self.horizontalLayout_9.setStretch(1, 2)

        self.horizontalLayout_15.addWidget(self.spd_operation)

        self.horizontalGroupBox_2 = QGroupBox(self.ExportSPD)
        self.horizontalGroupBox_2.setObjectName(u"horizontalGroupBox_2")
        self.horizontalGroupBox_2.setMaximumSize(QSize(16777215, 16777215))
        self.horizontalGroupBox_2.setStyleSheet(u"QGroupBox{ font-weight: bold; }")
        self.horizontalLayout_16 = QHBoxLayout(self.horizontalGroupBox_2)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(20, 4, 20, 4)
        self.btn_spd = QPushButton(self.horizontalGroupBox_2)
        self.btn_spd.setObjectName(u"btn_spd")
        self.btn_spd.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_16.addWidget(self.btn_spd)


        self.horizontalLayout_15.addWidget(self.horizontalGroupBox_2)

        self.horizontalGroupBox = QGroupBox(self.ExportSPD)
        self.horizontalGroupBox.setObjectName(u"horizontalGroupBox")
        self.horizontalGroupBox.setStyleSheet(u"QGroupBox{ font-weight: bold; }")
        self.horizontalLayout = QHBoxLayout(self.horizontalGroupBox)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(20, 4, 20, 4)
        self.btn_export = QPushButton(self.horizontalGroupBox)
        self.btn_export.setObjectName(u"btn_export")

        self.horizontalLayout.addWidget(self.btn_export)


        self.horizontalLayout_15.addWidget(self.horizontalGroupBox)

        self.horizontalLayout_15.setStretch(0, 4)
        self.horizontalLayout_15.setStretch(1, 3)
        self.horizontalLayout_15.setStretch(2, 3)

        self.verticalLayout_12.addWidget(self.ExportSPD)

        self.SPD_MainWidget = QWidget(self.tab_spd)
        self.SPD_MainWidget.setObjectName(u"SPD_MainWidget")
        sizePolicy.setHeightForWidth(self.SPD_MainWidget.sizePolicy().hasHeightForWidth())
        self.SPD_MainWidget.setSizePolicy(sizePolicy)
        self.horizontalLayout_17 = QHBoxLayout(self.SPD_MainWidget)
        self.horizontalLayout_17.setSpacing(2)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(-1, 2, -1, 2)
        self.widget_2 = QWidget(self.SPD_MainWidget)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy)
        self.verticalLayout_4 = QVBoxLayout(self.widget_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, 4, -1, -1)
        self.groupBox_2 = QGroupBox(self.widget_2)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMinimumSize(QSize(0, 100))
        self.groupBox_2.setMaximumSize(QSize(16777215, 100))
        self.groupBox_2.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.gridLayout_8 = QGridLayout(self.groupBox_2)
        self.gridLayout_8.setSpacing(2)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.gridLayout_8.setContentsMargins(12, 2, -1, 2)
        self.radioButton_slot_0 = QRadioButton(self.groupBox_2)
        self.radioButton_slot_0.setObjectName(u"radioButton_slot_0")

        self.gridLayout_8.addWidget(self.radioButton_slot_0, 0, 0, 1, 1)

        self.radioButton_slot_1 = QRadioButton(self.groupBox_2)
        self.radioButton_slot_1.setObjectName(u"radioButton_slot_1")

        self.gridLayout_8.addWidget(self.radioButton_slot_1, 0, 1, 1, 1)

        self.radioButton_slot_all = QRadioButton(self.groupBox_2)
        self.radioButton_slot_all.setObjectName(u"radioButton_slot_all")

        self.gridLayout_8.addWidget(self.radioButton_slot_all, 1, 2, 1, 1)

        self.radioButton_slot_2 = QRadioButton(self.groupBox_2)
        self.radioButton_slot_2.setObjectName(u"radioButton_slot_2")

        self.gridLayout_8.addWidget(self.radioButton_slot_2, 0, 2, 1, 1)

        self.radioButton_slot_4 = QRadioButton(self.groupBox_2)
        self.radioButton_slot_4.setObjectName(u"radioButton_slot_4")

        self.gridLayout_8.addWidget(self.radioButton_slot_4, 1, 1, 1, 1)

        self.radioButton_slot_3 = QRadioButton(self.groupBox_2)
        self.radioButton_slot_3.setObjectName(u"radioButton_slot_3")

        self.gridLayout_8.addWidget(self.radioButton_slot_3, 1, 0, 1, 1)

        self.label_hide = QLabel(self.groupBox_2)
        self.label_hide.setObjectName(u"label_hide")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_hide.sizePolicy().hasHeightForWidth())
        self.label_hide.setSizePolicy(sizePolicy1)

        self.gridLayout_8.addWidget(self.label_hide, 2, 1, 1, 1)

        self.gridLayout_8.setRowStretch(0, 1)
        self.gridLayout_8.setRowStretch(1, 1)
        self.gridLayout_8.setRowStretch(2, 1)
        self.gridLayout_8.setColumnStretch(0, 1)
        self.gridLayout_8.setColumnStretch(1, 1)
        self.gridLayout_8.setColumnStretch(2, 1)

        self.verticalLayout_4.addWidget(self.groupBox_2)

        self.tabWidget = QTabWidget(self.widget_2)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setUsesScrollButtons(False)
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.horizontalLayout_3 = QHBoxLayout(self.tab_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.formGroupBox = QGroupBox(self.tab_3)
        self.formGroupBox.setObjectName(u"formGroupBox")
        self.formLayout = QFormLayout(self.formGroupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setLabelAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label_4 = QLabel(self.formGroupBox)
        self.label_4.setObjectName(u"label_4")
        sizePolicy1.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy1)
        self.label_4.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.label_sdram_0 = QLabel(self.formGroupBox)
        self.label_sdram_0.setObjectName(u"label_sdram_0")
        sizePolicy1.setHeightForWidth(self.label_sdram_0.sizePolicy().hasHeightForWidth())
        self.label_sdram_0.setSizePolicy(sizePolicy1)
        self.label_sdram_0.setMinimumSize(QSize(80, 0))
        self.label_sdram_0.setIndent(4)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.label_sdram_0)

        self.label_7 = QLabel(self.formGroupBox)
        self.label_7.setObjectName(u"label_7")
        sizePolicy1.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy1)
        self.label_7.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.label_sdram_1 = QLabel(self.formGroupBox)
        self.label_sdram_1.setObjectName(u"label_sdram_1")
        sizePolicy1.setHeightForWidth(self.label_sdram_1.sizePolicy().hasHeightForWidth())
        self.label_sdram_1.setSizePolicy(sizePolicy1)
        self.label_sdram_1.setMinimumSize(QSize(80, 0))
        self.label_sdram_1.setIndent(4)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.label_sdram_1)

        self.label_10 = QLabel(self.formGroupBox)
        self.label_10.setObjectName(u"label_10")
        sizePolicy1.setHeightForWidth(self.label_10.sizePolicy().hasHeightForWidth())
        self.label_10.setSizePolicy(sizePolicy1)
        self.label_10.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_10)

        self.label_sdram_2 = QLabel(self.formGroupBox)
        self.label_sdram_2.setObjectName(u"label_sdram_2")
        sizePolicy1.setHeightForWidth(self.label_sdram_2.sizePolicy().hasHeightForWidth())
        self.label_sdram_2.setSizePolicy(sizePolicy1)
        self.label_sdram_2.setMinimumSize(QSize(80, 0))
        self.label_sdram_2.setIndent(4)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.label_sdram_2)

        self.label_12 = QLabel(self.formGroupBox)
        self.label_12.setObjectName(u"label_12")
        sizePolicy1.setHeightForWidth(self.label_12.sizePolicy().hasHeightForWidth())
        self.label_12.setSizePolicy(sizePolicy1)
        self.label_12.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_12)

        self.label_sdram_3 = QLabel(self.formGroupBox)
        self.label_sdram_3.setObjectName(u"label_sdram_3")
        sizePolicy1.setHeightForWidth(self.label_sdram_3.sizePolicy().hasHeightForWidth())
        self.label_sdram_3.setSizePolicy(sizePolicy1)
        self.label_sdram_3.setMinimumSize(QSize(80, 0))
        self.label_sdram_3.setIndent(4)

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.label_sdram_3)

        self.label_14 = QLabel(self.formGroupBox)
        self.label_14.setObjectName(u"label_14")
        sizePolicy1.setHeightForWidth(self.label_14.sizePolicy().hasHeightForWidth())
        self.label_14.setSizePolicy(sizePolicy1)
        self.label_14.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_14)

        self.label_sdram_4 = QLabel(self.formGroupBox)
        self.label_sdram_4.setObjectName(u"label_sdram_4")
        sizePolicy1.setHeightForWidth(self.label_sdram_4.sizePolicy().hasHeightForWidth())
        self.label_sdram_4.setSizePolicy(sizePolicy1)
        self.label_sdram_4.setMinimumSize(QSize(80, 0))
        self.label_sdram_4.setIndent(4)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.label_sdram_4)

        self.label_23 = QLabel(self.formGroupBox)
        self.label_23.setObjectName(u"label_23")
        sizePolicy1.setHeightForWidth(self.label_23.sizePolicy().hasHeightForWidth())
        self.label_23.setSizePolicy(sizePolicy1)
        self.label_23.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_23)

        self.label_sdram_5 = QLabel(self.formGroupBox)
        self.label_sdram_5.setObjectName(u"label_sdram_5")
        sizePolicy1.setHeightForWidth(self.label_sdram_5.sizePolicy().hasHeightForWidth())
        self.label_sdram_5.setSizePolicy(sizePolicy1)
        self.label_sdram_5.setMinimumSize(QSize(80, 0))
        self.label_sdram_5.setIndent(4)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.label_sdram_5)

        self.label_25 = QLabel(self.formGroupBox)
        self.label_25.setObjectName(u"label_25")
        sizePolicy1.setHeightForWidth(self.label_25.sizePolicy().hasHeightForWidth())
        self.label_25.setSizePolicy(sizePolicy1)
        self.label_25.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_25)

        self.label_sdram_6 = QLabel(self.formGroupBox)
        self.label_sdram_6.setObjectName(u"label_sdram_6")
        sizePolicy1.setHeightForWidth(self.label_sdram_6.sizePolicy().hasHeightForWidth())
        self.label_sdram_6.setSizePolicy(sizePolicy1)
        self.label_sdram_6.setMinimumSize(QSize(80, 0))
        self.label_sdram_6.setIndent(4)

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.label_sdram_6)

        self.label_26 = QLabel(self.formGroupBox)
        self.label_26.setObjectName(u"label_26")
        sizePolicy1.setHeightForWidth(self.label_26.sizePolicy().hasHeightForWidth())
        self.label_26.setSizePolicy(sizePolicy1)
        self.label_26.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_26)

        self.label_sdram_7 = QLabel(self.formGroupBox)
        self.label_sdram_7.setObjectName(u"label_sdram_7")
        sizePolicy1.setHeightForWidth(self.label_sdram_7.sizePolicy().hasHeightForWidth())
        self.label_sdram_7.setSizePolicy(sizePolicy1)
        self.label_sdram_7.setMinimumSize(QSize(80, 0))
        self.label_sdram_7.setIndent(4)

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.label_sdram_7)

        self.label_27 = QLabel(self.formGroupBox)
        self.label_27.setObjectName(u"label_27")
        sizePolicy1.setHeightForWidth(self.label_27.sizePolicy().hasHeightForWidth())
        self.label_27.setSizePolicy(sizePolicy1)
        self.label_27.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_27)

        self.label_sdram_8 = QLabel(self.formGroupBox)
        self.label_sdram_8.setObjectName(u"label_sdram_8")
        sizePolicy1.setHeightForWidth(self.label_sdram_8.sizePolicy().hasHeightForWidth())
        self.label_sdram_8.setSizePolicy(sizePolicy1)
        self.label_sdram_8.setMinimumSize(QSize(80, 0))
        self.label_sdram_8.setIndent(4)

        self.formLayout.setWidget(8, QFormLayout.ItemRole.FieldRole, self.label_sdram_8)

        self.label_30 = QLabel(self.formGroupBox)
        self.label_30.setObjectName(u"label_30")
        sizePolicy1.setHeightForWidth(self.label_30.sizePolicy().hasHeightForWidth())
        self.label_30.setSizePolicy(sizePolicy1)
        self.label_30.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(9, QFormLayout.ItemRole.LabelRole, self.label_30)

        self.label_sdram_9 = QLabel(self.formGroupBox)
        self.label_sdram_9.setObjectName(u"label_sdram_9")
        sizePolicy1.setHeightForWidth(self.label_sdram_9.sizePolicy().hasHeightForWidth())
        self.label_sdram_9.setSizePolicy(sizePolicy1)
        self.label_sdram_9.setMinimumSize(QSize(80, 0))
        self.label_sdram_9.setIndent(4)

        self.formLayout.setWidget(9, QFormLayout.ItemRole.FieldRole, self.label_sdram_9)

        self.label_28 = QLabel(self.formGroupBox)
        self.label_28.setObjectName(u"label_28")
        sizePolicy1.setHeightForWidth(self.label_28.sizePolicy().hasHeightForWidth())
        self.label_28.setSizePolicy(sizePolicy1)
        self.label_28.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(10, QFormLayout.ItemRole.LabelRole, self.label_28)

        self.label_sdram_10 = QLabel(self.formGroupBox)
        self.label_sdram_10.setObjectName(u"label_sdram_10")
        sizePolicy1.setHeightForWidth(self.label_sdram_10.sizePolicy().hasHeightForWidth())
        self.label_sdram_10.setSizePolicy(sizePolicy1)
        self.label_sdram_10.setMinimumSize(QSize(80, 0))
        self.label_sdram_10.setIndent(4)

        self.formLayout.setWidget(10, QFormLayout.ItemRole.FieldRole, self.label_sdram_10)

        self.label_29 = QLabel(self.formGroupBox)
        self.label_29.setObjectName(u"label_29")
        sizePolicy1.setHeightForWidth(self.label_29.sizePolicy().hasHeightForWidth())
        self.label_29.setSizePolicy(sizePolicy1)
        self.label_29.setMinimumSize(QSize(80, 0))

        self.formLayout.setWidget(11, QFormLayout.ItemRole.LabelRole, self.label_29)

        self.label_sdram_11 = QLabel(self.formGroupBox)
        self.label_sdram_11.setObjectName(u"label_sdram_11")
        sizePolicy1.setHeightForWidth(self.label_sdram_11.sizePolicy().hasHeightForWidth())
        self.label_sdram_11.setSizePolicy(sizePolicy1)
        self.label_sdram_11.setMinimumSize(QSize(80, 0))
        self.label_sdram_11.setIndent(4)

        self.formLayout.setWidget(11, QFormLayout.ItemRole.FieldRole, self.label_sdram_11)


        self.horizontalLayout_3.addWidget(self.formGroupBox)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.horizontalLayout_5 = QHBoxLayout(self.tab_4)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.groupBox = QGroupBox(self.tab_4)
        self.groupBox.setObjectName(u"groupBox")
        self.formLayout_4 = QFormLayout(self.groupBox)
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.formLayout_4.setLabelAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.formLayout_4.setContentsMargins(6, 6, 6, 6)
        self.label_38 = QLabel(self.groupBox)
        self.label_38.setObjectName(u"label_38")
        sizePolicy1.setHeightForWidth(self.label_38.sizePolicy().hasHeightForWidth())
        self.label_38.setSizePolicy(sizePolicy1)
        self.label_38.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_38)

        self.label_manufac_1 = QLabel(self.groupBox)
        self.label_manufac_1.setObjectName(u"label_manufac_1")
        sizePolicy1.setHeightForWidth(self.label_manufac_1.sizePolicy().hasHeightForWidth())
        self.label_manufac_1.setSizePolicy(sizePolicy1)
        self.label_manufac_1.setMinimumSize(QSize(80, 0))
        self.label_manufac_1.setIndent(4)

        self.formLayout_4.setWidget(2, QFormLayout.ItemRole.FieldRole, self.label_manufac_1)

        self.label_40 = QLabel(self.groupBox)
        self.label_40.setObjectName(u"label_40")
        sizePolicy1.setHeightForWidth(self.label_40.sizePolicy().hasHeightForWidth())
        self.label_40.setSizePolicy(sizePolicy1)
        self.label_40.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_40)

        self.label_manufac_0 = QLabel(self.groupBox)
        self.label_manufac_0.setObjectName(u"label_manufac_0")
        sizePolicy1.setHeightForWidth(self.label_manufac_0.sizePolicy().hasHeightForWidth())
        self.label_manufac_0.setSizePolicy(sizePolicy1)
        self.label_manufac_0.setMinimumSize(QSize(80, 0))
        self.label_manufac_0.setIndent(4)

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.FieldRole, self.label_manufac_0)

        self.label_42 = QLabel(self.groupBox)
        self.label_42.setObjectName(u"label_42")
        sizePolicy1.setHeightForWidth(self.label_42.sizePolicy().hasHeightForWidth())
        self.label_42.setSizePolicy(sizePolicy1)
        self.label_42.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_42)

        self.label_manufac_2 = QLabel(self.groupBox)
        self.label_manufac_2.setObjectName(u"label_manufac_2")
        sizePolicy1.setHeightForWidth(self.label_manufac_2.sizePolicy().hasHeightForWidth())
        self.label_manufac_2.setSizePolicy(sizePolicy1)
        self.label_manufac_2.setMinimumSize(QSize(80, 0))
        self.label_manufac_2.setIndent(4)

        self.formLayout_4.setWidget(3, QFormLayout.ItemRole.FieldRole, self.label_manufac_2)

        self.label_44 = QLabel(self.groupBox)
        self.label_44.setObjectName(u"label_44")
        sizePolicy1.setHeightForWidth(self.label_44.sizePolicy().hasHeightForWidth())
        self.label_44.setSizePolicy(sizePolicy1)
        self.label_44.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_44)

        self.label_manufac_3 = QLabel(self.groupBox)
        self.label_manufac_3.setObjectName(u"label_manufac_3")
        sizePolicy1.setHeightForWidth(self.label_manufac_3.sizePolicy().hasHeightForWidth())
        self.label_manufac_3.setSizePolicy(sizePolicy1)
        self.label_manufac_3.setMinimumSize(QSize(80, 0))
        self.label_manufac_3.setIndent(4)

        self.formLayout_4.setWidget(4, QFormLayout.ItemRole.FieldRole, self.label_manufac_3)

        self.label_46 = QLabel(self.groupBox)
        self.label_46.setObjectName(u"label_46")
        sizePolicy1.setHeightForWidth(self.label_46.sizePolicy().hasHeightForWidth())
        self.label_46.setSizePolicy(sizePolicy1)
        self.label_46.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_46)

        self.label_manufac_4 = QLabel(self.groupBox)
        self.label_manufac_4.setObjectName(u"label_manufac_4")
        sizePolicy1.setHeightForWidth(self.label_manufac_4.sizePolicy().hasHeightForWidth())
        self.label_manufac_4.setSizePolicy(sizePolicy1)
        self.label_manufac_4.setMinimumSize(QSize(80, 0))
        self.label_manufac_4.setIndent(4)

        self.formLayout_4.setWidget(5, QFormLayout.ItemRole.FieldRole, self.label_manufac_4)

        self.label_48 = QLabel(self.groupBox)
        self.label_48.setObjectName(u"label_48")
        sizePolicy1.setHeightForWidth(self.label_48.sizePolicy().hasHeightForWidth())
        self.label_48.setSizePolicy(sizePolicy1)
        self.label_48.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_48)

        self.label_manufac_5 = QLabel(self.groupBox)
        self.label_manufac_5.setObjectName(u"label_manufac_5")
        sizePolicy1.setHeightForWidth(self.label_manufac_5.sizePolicy().hasHeightForWidth())
        self.label_manufac_5.setSizePolicy(sizePolicy1)
        self.label_manufac_5.setMinimumSize(QSize(80, 0))
        self.label_manufac_5.setIndent(4)

        self.formLayout_4.setWidget(6, QFormLayout.ItemRole.FieldRole, self.label_manufac_5)

        self.label_50 = QLabel(self.groupBox)
        self.label_50.setObjectName(u"label_50")
        sizePolicy1.setHeightForWidth(self.label_50.sizePolicy().hasHeightForWidth())
        self.label_50.setSizePolicy(sizePolicy1)
        self.label_50.setMinimumSize(QSize(80, 0))

        self.formLayout_4.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_50)

        self.label_manufac_6 = QLabel(self.groupBox)
        self.label_manufac_6.setObjectName(u"label_manufac_6")
        sizePolicy1.setHeightForWidth(self.label_manufac_6.sizePolicy().hasHeightForWidth())
        self.label_manufac_6.setSizePolicy(sizePolicy1)
        self.label_manufac_6.setMinimumSize(QSize(80, 0))
        self.label_manufac_6.setIndent(4)

        self.formLayout_4.setWidget(7, QFormLayout.ItemRole.FieldRole, self.label_manufac_6)


        self.horizontalLayout_5.addWidget(self.groupBox)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.horizontalLayout_6 = QHBoxLayout(self.tab_5)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.groupBox1 = QGroupBox(self.tab_5)
        self.groupBox1.setObjectName(u"groupBox1")
        sizePolicy.setHeightForWidth(self.groupBox1.sizePolicy().hasHeightForWidth())
        self.groupBox1.setSizePolicy(sizePolicy)
        self.formLayout_3 = QFormLayout(self.groupBox1)
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.label_52 = QLabel(self.groupBox1)
        self.label_52.setObjectName(u"label_52")
        sizePolicy1.setHeightForWidth(self.label_52.sizePolicy().hasHeightForWidth())
        self.label_52.setSizePolicy(sizePolicy1)
        self.label_52.setMinimumSize(QSize(80, 0))

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_52)

        self.label_clk_0 = QLabel(self.groupBox1)
        self.label_clk_0.setObjectName(u"label_clk_0")
        sizePolicy1.setHeightForWidth(self.label_clk_0.sizePolicy().hasHeightForWidth())
        self.label_clk_0.setSizePolicy(sizePolicy1)
        self.label_clk_0.setMinimumSize(QSize(80, 0))
        self.label_clk_0.setMaximumSize(QSize(350, 16777215))
        self.label_clk_0.setWordWrap(True)
        self.label_clk_0.setIndent(4)

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.label_clk_0)

        self.label_57 = QLabel(self.groupBox1)
        self.label_57.setObjectName(u"label_57")
        sizePolicy1.setHeightForWidth(self.label_57.sizePolicy().hasHeightForWidth())
        self.label_57.setSizePolicy(sizePolicy1)
        self.label_57.setMinimumSize(QSize(80, 0))

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_57)

        self.label_clk_1 = QLabel(self.groupBox1)
        self.label_clk_1.setObjectName(u"label_clk_1")
        sizePolicy1.setHeightForWidth(self.label_clk_1.sizePolicy().hasHeightForWidth())
        self.label_clk_1.setSizePolicy(sizePolicy1)
        self.label_clk_1.setMinimumSize(QSize(80, 0))
        self.label_clk_1.setIndent(4)

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.label_clk_1)

        self.label_54 = QLabel(self.groupBox1)
        self.label_54.setObjectName(u"label_54")
        sizePolicy1.setHeightForWidth(self.label_54.sizePolicy().hasHeightForWidth())
        self.label_54.setSizePolicy(sizePolicy1)
        self.label_54.setMinimumSize(QSize(80, 0))

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_54)

        self.label_clk_2 = QLabel(self.groupBox1)
        self.label_clk_2.setObjectName(u"label_clk_2")
        sizePolicy1.setHeightForWidth(self.label_clk_2.sizePolicy().hasHeightForWidth())
        self.label_clk_2.setSizePolicy(sizePolicy1)
        self.label_clk_2.setMinimumSize(QSize(80, 0))
        self.label_clk_2.setIndent(4)

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.FieldRole, self.label_clk_2)

        self.label_58 = QLabel(self.groupBox1)
        self.label_58.setObjectName(u"label_58")
        sizePolicy1.setHeightForWidth(self.label_58.sizePolicy().hasHeightForWidth())
        self.label_58.setSizePolicy(sizePolicy1)
        self.label_58.setMinimumSize(QSize(80, 0))

        self.formLayout_3.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_58)

        self.label_clk_3 = QLabel(self.groupBox1)
        self.label_clk_3.setObjectName(u"label_clk_3")
        sizePolicy1.setHeightForWidth(self.label_clk_3.sizePolicy().hasHeightForWidth())
        self.label_clk_3.setSizePolicy(sizePolicy1)
        self.label_clk_3.setMinimumSize(QSize(80, 0))
        self.label_clk_3.setIndent(4)

        self.formLayout_3.setWidget(3, QFormLayout.ItemRole.FieldRole, self.label_clk_3)

        self.label_60 = QLabel(self.groupBox1)
        self.label_60.setObjectName(u"label_60")
        sizePolicy1.setHeightForWidth(self.label_60.sizePolicy().hasHeightForWidth())
        self.label_60.setSizePolicy(sizePolicy1)
        self.label_60.setMinimumSize(QSize(80, 0))

        self.formLayout_3.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_60)

        self.label_clk_4 = QLabel(self.groupBox1)
        self.label_clk_4.setObjectName(u"label_clk_4")
        sizePolicy1.setHeightForWidth(self.label_clk_4.sizePolicy().hasHeightForWidth())
        self.label_clk_4.setSizePolicy(sizePolicy1)
        self.label_clk_4.setMinimumSize(QSize(80, 0))
        self.label_clk_4.setMaximumSize(QSize(16777215, 16777215))
        self.label_clk_4.setIndent(4)

        self.formLayout_3.setWidget(4, QFormLayout.ItemRole.FieldRole, self.label_clk_4)


        self.horizontalLayout_6.addWidget(self.groupBox1)

        self.tabWidget.addTab(self.tab_5, "")
        self.tab_6 = QWidget()
        self.tab_6.setObjectName(u"tab_6")
        self.horizontalLayout_12 = QHBoxLayout(self.tab_6)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.groupBox2 = QGroupBox(self.tab_6)
        self.groupBox2.setObjectName(u"groupBox2")
        sizePolicy.setHeightForWidth(self.groupBox2.sizePolicy().hasHeightForWidth())
        self.groupBox2.setSizePolicy(sizePolicy)
        self.groupBox2.setFlat(False)
        self.groupBox2.setCheckable(False)
        self.formLayout_2 = QFormLayout(self.groupBox2)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.label_62 = QLabel(self.groupBox2)
        self.label_62.setObjectName(u"label_62")
        sizePolicy1.setHeightForWidth(self.label_62.sizePolicy().hasHeightForWidth())
        self.label_62.setSizePolicy(sizePolicy1)
        self.label_62.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_62)

        self.label_specific_0 = QLabel(self.groupBox2)
        self.label_specific_0.setObjectName(u"label_specific_0")
        sizePolicy1.setHeightForWidth(self.label_specific_0.sizePolicy().hasHeightForWidth())
        self.label_specific_0.setSizePolicy(sizePolicy1)
        self.label_specific_0.setMinimumSize(QSize(80, 0))
        self.label_specific_0.setIndent(4)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.label_specific_0)

        self.label_64 = QLabel(self.groupBox2)
        self.label_64.setObjectName(u"label_64")
        sizePolicy1.setHeightForWidth(self.label_64.sizePolicy().hasHeightForWidth())
        self.label_64.setSizePolicy(sizePolicy1)
        self.label_64.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_64)

        self.label_specific_1 = QLabel(self.groupBox2)
        self.label_specific_1.setObjectName(u"label_specific_1")
        sizePolicy1.setHeightForWidth(self.label_specific_1.sizePolicy().hasHeightForWidth())
        self.label_specific_1.setSizePolicy(sizePolicy1)
        self.label_specific_1.setMinimumSize(QSize(80, 0))
        self.label_specific_1.setIndent(4)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.label_specific_1)

        self.label_66 = QLabel(self.groupBox2)
        self.label_66.setObjectName(u"label_66")
        sizePolicy1.setHeightForWidth(self.label_66.sizePolicy().hasHeightForWidth())
        self.label_66.setSizePolicy(sizePolicy1)
        self.label_66.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_66)

        self.label_specific_2 = QLabel(self.groupBox2)
        self.label_specific_2.setObjectName(u"label_specific_2")
        sizePolicy1.setHeightForWidth(self.label_specific_2.sizePolicy().hasHeightForWidth())
        self.label_specific_2.setSizePolicy(sizePolicy1)
        self.label_specific_2.setMinimumSize(QSize(80, 0))
        self.label_specific_2.setIndent(4)

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.label_specific_2)

        self.label_72 = QLabel(self.groupBox2)
        self.label_72.setObjectName(u"label_72")
        sizePolicy1.setHeightForWidth(self.label_72.sizePolicy().hasHeightForWidth())
        self.label_72.setSizePolicy(sizePolicy1)
        self.label_72.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_72)

        self.label_specific_3 = QLabel(self.groupBox2)
        self.label_specific_3.setObjectName(u"label_specific_3")
        sizePolicy1.setHeightForWidth(self.label_specific_3.sizePolicy().hasHeightForWidth())
        self.label_specific_3.setSizePolicy(sizePolicy1)
        self.label_specific_3.setMinimumSize(QSize(80, 0))
        self.label_specific_3.setIndent(4)

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.label_specific_3)

        self.label_68 = QLabel(self.groupBox2)
        self.label_68.setObjectName(u"label_68")
        sizePolicy1.setHeightForWidth(self.label_68.sizePolicy().hasHeightForWidth())
        self.label_68.setSizePolicy(sizePolicy1)
        self.label_68.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_68)

        self.label_specific_4 = QLabel(self.groupBox2)
        self.label_specific_4.setObjectName(u"label_specific_4")
        sizePolicy1.setHeightForWidth(self.label_specific_4.sizePolicy().hasHeightForWidth())
        self.label_specific_4.setSizePolicy(sizePolicy1)
        self.label_specific_4.setMinimumSize(QSize(80, 0))
        self.label_specific_4.setIndent(4)

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.label_specific_4)

        self.label_70 = QLabel(self.groupBox2)
        self.label_70.setObjectName(u"label_70")
        sizePolicy1.setHeightForWidth(self.label_70.sizePolicy().hasHeightForWidth())
        self.label_70.setSizePolicy(sizePolicy1)
        self.label_70.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_70)

        self.label_specific_5 = QLabel(self.groupBox2)
        self.label_specific_5.setObjectName(u"label_specific_5")
        sizePolicy1.setHeightForWidth(self.label_specific_5.sizePolicy().hasHeightForWidth())
        self.label_specific_5.setSizePolicy(sizePolicy1)
        self.label_specific_5.setMinimumSize(QSize(80, 0))
        self.label_specific_5.setIndent(4)

        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.FieldRole, self.label_specific_5)

        self.label_76 = QLabel(self.groupBox2)
        self.label_76.setObjectName(u"label_76")
        sizePolicy1.setHeightForWidth(self.label_76.sizePolicy().hasHeightForWidth())
        self.label_76.setSizePolicy(sizePolicy1)
        self.label_76.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_76)

        self.label_specific_6 = QLabel(self.groupBox2)
        self.label_specific_6.setObjectName(u"label_specific_6")
        sizePolicy1.setHeightForWidth(self.label_specific_6.sizePolicy().hasHeightForWidth())
        self.label_specific_6.setSizePolicy(sizePolicy1)
        self.label_specific_6.setMinimumSize(QSize(80, 0))
        self.label_specific_6.setIndent(4)

        self.formLayout_2.setWidget(6, QFormLayout.ItemRole.FieldRole, self.label_specific_6)

        self.label_78 = QLabel(self.groupBox2)
        self.label_78.setObjectName(u"label_78")
        sizePolicy1.setHeightForWidth(self.label_78.sizePolicy().hasHeightForWidth())
        self.label_78.setSizePolicy(sizePolicy1)
        self.label_78.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_78)

        self.label_specific_7 = QLabel(self.groupBox2)
        self.label_specific_7.setObjectName(u"label_specific_7")
        sizePolicy1.setHeightForWidth(self.label_specific_7.sizePolicy().hasHeightForWidth())
        self.label_specific_7.setSizePolicy(sizePolicy1)
        self.label_specific_7.setMinimumSize(QSize(80, 0))
        self.label_specific_7.setIndent(4)

        self.formLayout_2.setWidget(7, QFormLayout.ItemRole.FieldRole, self.label_specific_7)

        self.label_81 = QLabel(self.groupBox2)
        self.label_81.setObjectName(u"label_81")
        sizePolicy1.setHeightForWidth(self.label_81.sizePolicy().hasHeightForWidth())
        self.label_81.setSizePolicy(sizePolicy1)
        self.label_81.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_81)

        self.label_specific_8 = QLabel(self.groupBox2)
        self.label_specific_8.setObjectName(u"label_specific_8")
        sizePolicy1.setHeightForWidth(self.label_specific_8.sizePolicy().hasHeightForWidth())
        self.label_specific_8.setSizePolicy(sizePolicy1)
        self.label_specific_8.setMinimumSize(QSize(80, 0))
        self.label_specific_8.setIndent(4)

        self.formLayout_2.setWidget(8, QFormLayout.ItemRole.FieldRole, self.label_specific_8)

        self.label_69 = QLabel(self.groupBox2)
        self.label_69.setObjectName(u"label_69")
        sizePolicy1.setHeightForWidth(self.label_69.sizePolicy().hasHeightForWidth())
        self.label_69.setSizePolicy(sizePolicy1)
        self.label_69.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(9, QFormLayout.ItemRole.LabelRole, self.label_69)

        self.label_specific_9 = QLabel(self.groupBox2)
        self.label_specific_9.setObjectName(u"label_specific_9")
        sizePolicy1.setHeightForWidth(self.label_specific_9.sizePolicy().hasHeightForWidth())
        self.label_specific_9.setSizePolicy(sizePolicy1)
        self.label_specific_9.setMinimumSize(QSize(80, 0))
        self.label_specific_9.setIndent(4)

        self.formLayout_2.setWidget(9, QFormLayout.ItemRole.FieldRole, self.label_specific_9)

        self.label_79 = QLabel(self.groupBox2)
        self.label_79.setObjectName(u"label_79")
        sizePolicy1.setHeightForWidth(self.label_79.sizePolicy().hasHeightForWidth())
        self.label_79.setSizePolicy(sizePolicy1)
        self.label_79.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(10, QFormLayout.ItemRole.LabelRole, self.label_79)

        self.label_specific_10 = QLabel(self.groupBox2)
        self.label_specific_10.setObjectName(u"label_specific_10")
        sizePolicy1.setHeightForWidth(self.label_specific_10.sizePolicy().hasHeightForWidth())
        self.label_specific_10.setSizePolicy(sizePolicy1)
        self.label_specific_10.setMinimumSize(QSize(80, 0))
        self.label_specific_10.setIndent(4)

        self.formLayout_2.setWidget(10, QFormLayout.ItemRole.FieldRole, self.label_specific_10)

        self.label_85 = QLabel(self.groupBox2)
        self.label_85.setObjectName(u"label_85")
        sizePolicy1.setHeightForWidth(self.label_85.sizePolicy().hasHeightForWidth())
        self.label_85.setSizePolicy(sizePolicy1)
        self.label_85.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(11, QFormLayout.ItemRole.LabelRole, self.label_85)

        self.label_specific_11 = QLabel(self.groupBox2)
        self.label_specific_11.setObjectName(u"label_specific_11")
        sizePolicy1.setHeightForWidth(self.label_specific_11.sizePolicy().hasHeightForWidth())
        self.label_specific_11.setSizePolicy(sizePolicy1)
        self.label_specific_11.setMinimumSize(QSize(80, 0))
        self.label_specific_11.setIndent(4)

        self.formLayout_2.setWidget(11, QFormLayout.ItemRole.FieldRole, self.label_specific_11)

        self.label_86 = QLabel(self.groupBox2)
        self.label_86.setObjectName(u"label_86")
        sizePolicy1.setHeightForWidth(self.label_86.sizePolicy().hasHeightForWidth())
        self.label_86.setSizePolicy(sizePolicy1)
        self.label_86.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(12, QFormLayout.ItemRole.LabelRole, self.label_86)

        self.label_specific_12 = QLabel(self.groupBox2)
        self.label_specific_12.setObjectName(u"label_specific_12")
        sizePolicy1.setHeightForWidth(self.label_specific_12.sizePolicy().hasHeightForWidth())
        self.label_specific_12.setSizePolicy(sizePolicy1)
        self.label_specific_12.setMinimumSize(QSize(80, 0))
        self.label_specific_12.setIndent(4)

        self.formLayout_2.setWidget(12, QFormLayout.ItemRole.FieldRole, self.label_specific_12)

        self.label_89 = QLabel(self.groupBox2)
        self.label_89.setObjectName(u"label_89")
        sizePolicy1.setHeightForWidth(self.label_89.sizePolicy().hasHeightForWidth())
        self.label_89.setSizePolicy(sizePolicy1)
        self.label_89.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(13, QFormLayout.ItemRole.LabelRole, self.label_89)

        self.label_specific_13 = QLabel(self.groupBox2)
        self.label_specific_13.setObjectName(u"label_specific_13")
        sizePolicy1.setHeightForWidth(self.label_specific_13.sizePolicy().hasHeightForWidth())
        self.label_specific_13.setSizePolicy(sizePolicy1)
        self.label_specific_13.setMinimumSize(QSize(80, 0))
        self.label_specific_13.setIndent(4)

        self.formLayout_2.setWidget(13, QFormLayout.ItemRole.FieldRole, self.label_specific_13)

        self.label_91 = QLabel(self.groupBox2)
        self.label_91.setObjectName(u"label_91")
        sizePolicy1.setHeightForWidth(self.label_91.sizePolicy().hasHeightForWidth())
        self.label_91.setSizePolicy(sizePolicy1)
        self.label_91.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(14, QFormLayout.ItemRole.LabelRole, self.label_91)

        self.label_specific_14 = QLabel(self.groupBox2)
        self.label_specific_14.setObjectName(u"label_specific_14")
        sizePolicy1.setHeightForWidth(self.label_specific_14.sizePolicy().hasHeightForWidth())
        self.label_specific_14.setSizePolicy(sizePolicy1)
        self.label_specific_14.setMinimumSize(QSize(80, 0))
        self.label_specific_14.setIndent(4)

        self.formLayout_2.setWidget(14, QFormLayout.ItemRole.FieldRole, self.label_specific_14)

        self.label_94 = QLabel(self.groupBox2)
        self.label_94.setObjectName(u"label_94")
        sizePolicy1.setHeightForWidth(self.label_94.sizePolicy().hasHeightForWidth())
        self.label_94.setSizePolicy(sizePolicy1)
        self.label_94.setMinimumSize(QSize(80, 0))

        self.formLayout_2.setWidget(15, QFormLayout.ItemRole.LabelRole, self.label_94)

        self.label_specific_15 = QLabel(self.groupBox2)
        self.label_specific_15.setObjectName(u"label_specific_15")
        sizePolicy1.setHeightForWidth(self.label_specific_15.sizePolicy().hasHeightForWidth())
        self.label_specific_15.setSizePolicy(sizePolicy1)
        self.label_specific_15.setMinimumSize(QSize(80, 0))
        self.label_specific_15.setIndent(4)

        self.formLayout_2.setWidget(15, QFormLayout.ItemRole.FieldRole, self.label_specific_15)

        self.label_74 = QLabel(self.groupBox2)
        self.label_74.setObjectName(u"label_74")
        sizePolicy1.setHeightForWidth(self.label_74.sizePolicy().hasHeightForWidth())
        self.label_74.setSizePolicy(sizePolicy1)

        self.formLayout_2.setWidget(16, QFormLayout.ItemRole.LabelRole, self.label_74)


        self.horizontalLayout_12.addWidget(self.groupBox2)

        self.tabWidget.addTab(self.tab_6, "")

        self.verticalLayout_4.addWidget(self.tabWidget)

        self.verticalLayout_4.setStretch(1, 4)

        self.horizontalLayout_17.addWidget(self.widget_2)

        self.widget = QWidget(self.SPD_MainWidget)
        self.widget.setObjectName(u"widget")
        sizePolicy.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy)
        self.verticalLayout_11 = QVBoxLayout(self.widget)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(-1, 4, -1, -1)
        self.groupBox3 = QGroupBox(self.widget)
        self.groupBox3.setObjectName(u"groupBox3")
        self.groupBox3.setMinimumSize(QSize(0, 100))
        self.groupBox3.setMaximumSize(QSize(16777215, 100))
        self.groupBox3.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.gridLayout_7 = QGridLayout(self.groupBox3)
        self.gridLayout_7.setSpacing(2)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.gridLayout_7.setContentsMargins(12, 2, -1, 2)
        self.checkBox_slot_1 = QCheckBox(self.groupBox3)
        self.checkBox_slot_1.setObjectName(u"checkBox_slot_1")

        self.gridLayout_7.addWidget(self.checkBox_slot_1, 0, 1, 1, 1)

        self.checkBox_slot_2 = QCheckBox(self.groupBox3)
        self.checkBox_slot_2.setObjectName(u"checkBox_slot_2")

        self.gridLayout_7.addWidget(self.checkBox_slot_2, 0, 2, 1, 1)

        self.checkBox_slot_0 = QCheckBox(self.groupBox3)
        self.checkBox_slot_0.setObjectName(u"checkBox_slot_0")

        self.gridLayout_7.addWidget(self.checkBox_slot_0, 0, 0, 1, 1)

        self.checkBox_slot_3 = QCheckBox(self.groupBox3)
        self.checkBox_slot_3.setObjectName(u"checkBox_slot_3")

        self.gridLayout_7.addWidget(self.checkBox_slot_3, 1, 0, 1, 1)

        self.checkBox_slot_4 = QCheckBox(self.groupBox3)
        self.checkBox_slot_4.setObjectName(u"checkBox_slot_4")

        self.gridLayout_7.addWidget(self.checkBox_slot_4, 1, 1, 1, 1)

        self.checkBox_slot_all = QCheckBox(self.groupBox3)
        self.checkBox_slot_all.setObjectName(u"checkBox_slot_all")

        self.gridLayout_7.addWidget(self.checkBox_slot_all, 1, 2, 1, 1)

        self.btn_program_spd = QPushButton(self.groupBox3)
        self.btn_program_spd.setObjectName(u"btn_program_spd")

        self.gridLayout_7.addWidget(self.btn_program_spd, 2, 1, 1, 1)

        self.gridLayout_7.setRowStretch(0, 1)
        self.gridLayout_7.setRowStretch(1, 1)
        self.gridLayout_7.setRowStretch(2, 1)
        self.gridLayout_7.setColumnStretch(0, 1)
        self.gridLayout_7.setColumnStretch(1, 1)
        self.gridLayout_7.setColumnStretch(2, 1)

        self.verticalLayout_11.addWidget(self.groupBox3)

        self.tabWidget_2 = QTabWidget(self.widget)
        self.tabWidget_2.setObjectName(u"tabWidget_2")
        self.tabWidget_2.setUsesScrollButtons(False)
        self.tab_7 = QWidget()
        self.tab_7.setObjectName(u"tab_7")
        self.horizontalLayout_14 = QHBoxLayout(self.tab_7)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.formGroupBox1 = QGroupBox(self.tab_7)
        self.formGroupBox1.setObjectName(u"formGroupBox1")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.formGroupBox1.sizePolicy().hasHeightForWidth())
        self.formGroupBox1.setSizePolicy(sizePolicy2)
        self.formLayout_5 = QFormLayout(self.formGroupBox1)
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.formLayout_5.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.formLayout_5.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        self.formLayout_5.setLabelAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.label_95 = QLabel(self.formGroupBox1)
        self.label_95.setObjectName(u"label_95")
        sizePolicy1.setHeightForWidth(self.label_95.sizePolicy().hasHeightForWidth())
        self.label_95.setSizePolicy(sizePolicy1)
        self.label_95.setMinimumSize(QSize(350, 0))
        self.label_95.setWordWrap(False)

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_95)

        self.comboBox_sdram_0 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_0.addItem("")
        self.comboBox_sdram_0.addItem("")
        self.comboBox_sdram_0.setObjectName(u"comboBox_sdram_0")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_0.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_0.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_0)

        self.label_96 = QLabel(self.formGroupBox1)
        self.label_96.setObjectName(u"label_96")
        sizePolicy1.setHeightForWidth(self.label_96.sizePolicy().hasHeightForWidth())
        self.label_96.setSizePolicy(sizePolicy1)
        self.label_96.setMinimumSize(QSize(300, 0))
        self.label_96.setWordWrap(False)

        self.formLayout_5.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_96)

        self.comboBox_sdram_1 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_1.addItem("")
        self.comboBox_sdram_1.addItem("")
        self.comboBox_sdram_1.addItem("")
        self.comboBox_sdram_1.setObjectName(u"comboBox_sdram_1")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_1.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_1.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_1)

        self.label_97 = QLabel(self.formGroupBox1)
        self.label_97.setObjectName(u"label_97")
        sizePolicy1.setHeightForWidth(self.label_97.sizePolicy().hasHeightForWidth())
        self.label_97.setSizePolicy(sizePolicy1)
        self.label_97.setMinimumSize(QSize(300, 0))
        self.label_97.setWordWrap(False)

        self.formLayout_5.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_97)

        self.comboBox_sdram_2 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.addItem("")
        self.comboBox_sdram_2.setObjectName(u"comboBox_sdram_2")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_2.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_2.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_2)

        self.label_98 = QLabel(self.formGroupBox1)
        self.label_98.setObjectName(u"label_98")
        sizePolicy1.setHeightForWidth(self.label_98.sizePolicy().hasHeightForWidth())
        self.label_98.setSizePolicy(sizePolicy1)
        self.label_98.setMinimumSize(QSize(300, 0))
        self.label_98.setWordWrap(False)

        self.formLayout_5.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_98)

        self.comboBox_sdram_3 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.addItem("")
        self.comboBox_sdram_3.setObjectName(u"comboBox_sdram_3")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_3.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_3.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(3, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_3)

        self.label_99 = QLabel(self.formGroupBox1)
        self.label_99.setObjectName(u"label_99")
        sizePolicy1.setHeightForWidth(self.label_99.sizePolicy().hasHeightForWidth())
        self.label_99.setSizePolicy(sizePolicy1)
        self.label_99.setMinimumSize(QSize(300, 0))
        self.label_99.setWordWrap(False)

        self.formLayout_5.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_99)

        self.comboBox_sdram_4 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.addItem("")
        self.comboBox_sdram_4.setObjectName(u"comboBox_sdram_4")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_4.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_4.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_4)

        self.label_100 = QLabel(self.formGroupBox1)
        self.label_100.setObjectName(u"label_100")
        sizePolicy1.setHeightForWidth(self.label_100.sizePolicy().hasHeightForWidth())
        self.label_100.setSizePolicy(sizePolicy1)
        self.label_100.setMinimumSize(QSize(300, 0))
        self.label_100.setWordWrap(False)

        self.formLayout_5.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_100)

        self.comboBox_sdram_5 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.addItem("")
        self.comboBox_sdram_5.setObjectName(u"comboBox_sdram_5")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_5.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_5.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(5, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_5)

        self.label_101 = QLabel(self.formGroupBox1)
        self.label_101.setObjectName(u"label_101")
        sizePolicy1.setHeightForWidth(self.label_101.sizePolicy().hasHeightForWidth())
        self.label_101.setSizePolicy(sizePolicy1)
        self.label_101.setMinimumSize(QSize(300, 0))
        self.label_101.setWordWrap(False)

        self.formLayout_5.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_101)

        self.comboBox_sdram_6 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_6.addItem("")
        self.comboBox_sdram_6.addItem("")
        self.comboBox_sdram_6.addItem("")
        self.comboBox_sdram_6.addItem("")
        self.comboBox_sdram_6.setObjectName(u"comboBox_sdram_6")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_6.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_6.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(6, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_6)

        self.label_102 = QLabel(self.formGroupBox1)
        self.label_102.setObjectName(u"label_102")
        sizePolicy1.setHeightForWidth(self.label_102.sizePolicy().hasHeightForWidth())
        self.label_102.setSizePolicy(sizePolicy1)
        self.label_102.setMinimumSize(QSize(300, 0))
        self.label_102.setWordWrap(False)

        self.formLayout_5.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_102)

        self.comboBox_sdram_7 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_7.addItem("")
        self.comboBox_sdram_7.addItem("")
        self.comboBox_sdram_7.addItem("")
        self.comboBox_sdram_7.addItem("")
        self.comboBox_sdram_7.setObjectName(u"comboBox_sdram_7")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_7.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_7.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(7, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_7)

        self.label_103 = QLabel(self.formGroupBox1)
        self.label_103.setObjectName(u"label_103")
        sizePolicy1.setHeightForWidth(self.label_103.sizePolicy().hasHeightForWidth())
        self.label_103.setSizePolicy(sizePolicy1)
        self.label_103.setMinimumSize(QSize(300, 0))
        self.label_103.setWordWrap(False)

        self.formLayout_5.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_103)

        self.comboBox_sdram_8 = QComboBox(self.formGroupBox1)
        self.comboBox_sdram_8.addItem("")
        self.comboBox_sdram_8.addItem("")
        self.comboBox_sdram_8.addItem("")
        self.comboBox_sdram_8.setObjectName(u"comboBox_sdram_8")
        sizePolicy1.setHeightForWidth(self.comboBox_sdram_8.sizePolicy().hasHeightForWidth())
        self.comboBox_sdram_8.setSizePolicy(sizePolicy1)

        self.formLayout_5.setWidget(8, QFormLayout.ItemRole.FieldRole, self.comboBox_sdram_8)


        self.horizontalLayout_14.addWidget(self.formGroupBox1)

        self.tabWidget_2.addTab(self.tab_7, "")
        self.tab_8 = QWidget()
        self.tab_8.setObjectName(u"tab_8")
        sizePolicy.setHeightForWidth(self.tab_8.sizePolicy().hasHeightForWidth())
        self.tab_8.setSizePolicy(sizePolicy)
        self.horizontalLayout_18 = QHBoxLayout(self.tab_8)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.gridGroupBox_CL = QGroupBox(self.tab_8)
        self.gridGroupBox_CL.setObjectName(u"gridGroupBox_CL")
        sizePolicy.setHeightForWidth(self.gridGroupBox_CL.sizePolicy().hasHeightForWidth())
        self.gridGroupBox_CL.setSizePolicy(sizePolicy)
        self.gridGroupBox_CL.setMaximumSize(QSize(16777215, 16777215))
        self.gridLayout_6 = QGridLayout(self.gridGroupBox_CL)
        self.gridLayout_6.setSpacing(12)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(12, 12, 12, 12)
        self.checkBox_cl_0 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_0.setObjectName(u"checkBox_cl_0")

        self.gridLayout_6.addWidget(self.checkBox_cl_0, 0, 0, 1, 1)

        self.checkBox_cl_3 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_3.setObjectName(u"checkBox_cl_3")

        self.gridLayout_6.addWidget(self.checkBox_cl_3, 0, 3, 1, 1)

        self.checkBox_cl_1 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_1.setObjectName(u"checkBox_cl_1")

        self.gridLayout_6.addWidget(self.checkBox_cl_1, 0, 1, 1, 1)

        self.checkBox_cl_6 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_6.setObjectName(u"checkBox_cl_6")

        self.gridLayout_6.addWidget(self.checkBox_cl_6, 0, 6, 1, 1)

        self.checkBox_cl_9 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_9.setObjectName(u"checkBox_cl_9")

        self.gridLayout_6.addWidget(self.checkBox_cl_9, 1, 1, 1, 1)

        self.checkBox_cl_8 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_8.setObjectName(u"checkBox_cl_8")

        self.gridLayout_6.addWidget(self.checkBox_cl_8, 1, 0, 1, 1)

        self.checkBox_cl_4 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_4.setObjectName(u"checkBox_cl_4")

        self.gridLayout_6.addWidget(self.checkBox_cl_4, 0, 4, 1, 1)

        self.checkBox_cl_2 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_2.setObjectName(u"checkBox_cl_2")

        self.gridLayout_6.addWidget(self.checkBox_cl_2, 0, 2, 1, 1)

        self.checkBox_cl_5 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_5.setObjectName(u"checkBox_cl_5")

        self.gridLayout_6.addWidget(self.checkBox_cl_5, 0, 5, 1, 1)

        self.checkBox_cl_15 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_15.setObjectName(u"checkBox_cl_15")

        self.gridLayout_6.addWidget(self.checkBox_cl_15, 1, 7, 1, 1)

        self.checkBox_cl_12 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_12.setObjectName(u"checkBox_cl_12")

        self.gridLayout_6.addWidget(self.checkBox_cl_12, 1, 4, 1, 1)

        self.checkBox_cl_7 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_7.setObjectName(u"checkBox_cl_7")

        self.gridLayout_6.addWidget(self.checkBox_cl_7, 0, 7, 1, 1)

        self.checkBox_cl_11 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_11.setObjectName(u"checkBox_cl_11")

        self.gridLayout_6.addWidget(self.checkBox_cl_11, 1, 3, 1, 1)

        self.checkBox_cl_10 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_10.setObjectName(u"checkBox_cl_10")

        self.gridLayout_6.addWidget(self.checkBox_cl_10, 1, 2, 1, 1)

        self.checkBox_cl_16 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_16.setObjectName(u"checkBox_cl_16")

        self.gridLayout_6.addWidget(self.checkBox_cl_16, 2, 0, 1, 1)

        self.checkBox_cl_18 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_18.setObjectName(u"checkBox_cl_18")

        self.gridLayout_6.addWidget(self.checkBox_cl_18, 2, 2, 1, 1)

        self.checkBox_cl_17 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_17.setObjectName(u"checkBox_cl_17")

        self.gridLayout_6.addWidget(self.checkBox_cl_17, 2, 1, 1, 1)

        self.checkBox_cl_13 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_13.setObjectName(u"checkBox_cl_13")

        self.gridLayout_6.addWidget(self.checkBox_cl_13, 1, 5, 1, 1)

        self.checkBox_cl_14 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_14.setObjectName(u"checkBox_cl_14")

        self.gridLayout_6.addWidget(self.checkBox_cl_14, 1, 6, 1, 1)

        self.checkBox_cl_25 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_25.setObjectName(u"checkBox_cl_25")

        self.gridLayout_6.addWidget(self.checkBox_cl_25, 3, 1, 1, 1)

        self.checkBox_cl_21 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_21.setObjectName(u"checkBox_cl_21")

        self.gridLayout_6.addWidget(self.checkBox_cl_21, 2, 5, 1, 1)

        self.checkBox_cl_20 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_20.setObjectName(u"checkBox_cl_20")

        self.gridLayout_6.addWidget(self.checkBox_cl_20, 2, 4, 1, 1)

        self.checkBox_cl_26 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_26.setObjectName(u"checkBox_cl_26")

        self.gridLayout_6.addWidget(self.checkBox_cl_26, 3, 2, 1, 1)

        self.checkBox_cl_19 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_19.setObjectName(u"checkBox_cl_19")

        self.gridLayout_6.addWidget(self.checkBox_cl_19, 2, 3, 1, 1)

        self.checkBox_cl_24 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_24.setObjectName(u"checkBox_cl_24")

        self.gridLayout_6.addWidget(self.checkBox_cl_24, 3, 0, 1, 1)

        self.checkBox_cl_29 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_29.setObjectName(u"checkBox_cl_29")

        self.gridLayout_6.addWidget(self.checkBox_cl_29, 3, 5, 1, 1)

        self.checkBox_cl_22 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_22.setObjectName(u"checkBox_cl_22")

        self.gridLayout_6.addWidget(self.checkBox_cl_22, 2, 6, 1, 1)

        self.checkBox_cl_23 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_23.setObjectName(u"checkBox_cl_23")

        self.gridLayout_6.addWidget(self.checkBox_cl_23, 2, 7, 1, 1)

        self.checkBox_cl_27 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_27.setObjectName(u"checkBox_cl_27")

        self.gridLayout_6.addWidget(self.checkBox_cl_27, 3, 3, 1, 1)

        self.checkBox_cl_28 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_28.setObjectName(u"checkBox_cl_28")

        self.gridLayout_6.addWidget(self.checkBox_cl_28, 3, 4, 1, 1)

        self.checkBox_cl_34 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_34.setObjectName(u"checkBox_cl_34")

        self.gridLayout_6.addWidget(self.checkBox_cl_34, 4, 2, 1, 1)

        self.checkBox_cl_30 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_30.setObjectName(u"checkBox_cl_30")

        self.gridLayout_6.addWidget(self.checkBox_cl_30, 3, 6, 1, 1)

        self.checkBox_cl_32 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_32.setObjectName(u"checkBox_cl_32")

        self.gridLayout_6.addWidget(self.checkBox_cl_32, 4, 0, 1, 1)

        self.checkBox_cl_31 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_31.setObjectName(u"checkBox_cl_31")

        self.gridLayout_6.addWidget(self.checkBox_cl_31, 3, 7, 1, 1)

        self.checkBox_cl_33 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_33.setObjectName(u"checkBox_cl_33")

        self.gridLayout_6.addWidget(self.checkBox_cl_33, 4, 1, 1, 1)

        self.checkBox_cl_39 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_39.setObjectName(u"checkBox_cl_39")

        self.gridLayout_6.addWidget(self.checkBox_cl_39, 4, 7, 1, 1)

        self.checkBox_cl_38 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_38.setObjectName(u"checkBox_cl_38")

        self.gridLayout_6.addWidget(self.checkBox_cl_38, 4, 6, 1, 1)

        self.checkBox_cl_36 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_36.setObjectName(u"checkBox_cl_36")

        self.gridLayout_6.addWidget(self.checkBox_cl_36, 4, 4, 1, 1)

        self.checkBox_cl_37 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_37.setObjectName(u"checkBox_cl_37")

        self.gridLayout_6.addWidget(self.checkBox_cl_37, 4, 5, 1, 1)

        self.checkBox_cl_35 = QCheckBox(self.gridGroupBox_CL)
        self.checkBox_cl_35.setObjectName(u"checkBox_cl_35")

        self.gridLayout_6.addWidget(self.checkBox_cl_35, 4, 3, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 1, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_6.addItem(self.verticalSpacer_2, 5, 0, 1, 1)


        self.horizontalLayout_18.addWidget(self.gridGroupBox_CL)

        self.tabWidget_2.addTab(self.tab_8, "")
        self.tab_9 = QWidget()
        self.tab_9.setObjectName(u"tab_9")
        self.horizontalLayout_19 = QHBoxLayout(self.tab_9)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.formGroupBox_2 = QGroupBox(self.tab_9)
        self.formGroupBox_2.setObjectName(u"formGroupBox_2")
        sizePolicy2.setHeightForWidth(self.formGroupBox_2.sizePolicy().hasHeightForWidth())
        self.formGroupBox_2.setSizePolicy(sizePolicy2)
        self.formLayout_6 = QFormLayout(self.formGroupBox_2)
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.formLayout_6.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.formLayout_6.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        self.label_104 = QLabel(self.formGroupBox_2)
        self.label_104.setObjectName(u"label_104")
        sizePolicy1.setHeightForWidth(self.label_104.sizePolicy().hasHeightForWidth())
        self.label_104.setSizePolicy(sizePolicy1)
        self.label_104.setMinimumSize(QSize(350, 0))
        self.label_104.setWordWrap(False)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_104)

        self.spinBox_clk_0 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_0.setObjectName(u"spinBox_clk_0")
        self.spinBox_clk_0.setMinimum(0)
        self.spinBox_clk_0.setMaximum(65535)
        self.spinBox_clk_0.setValue(0)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_0)

        self.label_105 = QLabel(self.formGroupBox_2)
        self.label_105.setObjectName(u"label_105")
        sizePolicy1.setHeightForWidth(self.label_105.sizePolicy().hasHeightForWidth())
        self.label_105.setSizePolicy(sizePolicy1)
        self.label_105.setMinimumSize(QSize(350, 0))
        self.label_105.setWordWrap(False)

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_105)

        self.spinBox_clk_1 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_1.setObjectName(u"spinBox_clk_1")
        self.spinBox_clk_1.setMinimum(0)
        self.spinBox_clk_1.setMaximum(65535)
        self.spinBox_clk_1.setValue(0)

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_1)

        self.label_106 = QLabel(self.formGroupBox_2)
        self.label_106.setObjectName(u"label_106")
        sizePolicy1.setHeightForWidth(self.label_106.sizePolicy().hasHeightForWidth())
        self.label_106.setSizePolicy(sizePolicy1)
        self.label_106.setMinimumSize(QSize(350, 0))
        self.label_106.setWordWrap(False)

        self.formLayout_6.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_106)

        self.spinBox_clk_2 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_2.setObjectName(u"spinBox_clk_2")
        self.spinBox_clk_2.setMinimum(0)
        self.spinBox_clk_2.setMaximum(65535)
        self.spinBox_clk_2.setValue(0)

        self.formLayout_6.setWidget(2, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_2)

        self.label_107 = QLabel(self.formGroupBox_2)
        self.label_107.setObjectName(u"label_107")
        sizePolicy1.setHeightForWidth(self.label_107.sizePolicy().hasHeightForWidth())
        self.label_107.setSizePolicy(sizePolicy1)
        self.label_107.setMinimumSize(QSize(350, 0))
        self.label_107.setWordWrap(False)

        self.formLayout_6.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_107)

        self.spinBox_clk_3 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_3.setObjectName(u"spinBox_clk_3")
        self.spinBox_clk_3.setMinimum(0)
        self.spinBox_clk_3.setMaximum(65535)
        self.spinBox_clk_3.setValue(0)

        self.formLayout_6.setWidget(3, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_3)

        self.label_108 = QLabel(self.formGroupBox_2)
        self.label_108.setObjectName(u"label_108")
        sizePolicy1.setHeightForWidth(self.label_108.sizePolicy().hasHeightForWidth())
        self.label_108.setSizePolicy(sizePolicy1)
        self.label_108.setMinimumSize(QSize(350, 0))
        self.label_108.setWordWrap(False)

        self.formLayout_6.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_108)

        self.spinBox_clk_4 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_4.setObjectName(u"spinBox_clk_4")
        self.spinBox_clk_4.setMinimum(0)
        self.spinBox_clk_4.setMaximum(65535)
        self.spinBox_clk_4.setValue(0)

        self.formLayout_6.setWidget(4, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_4)

        self.label_111 = QLabel(self.formGroupBox_2)
        self.label_111.setObjectName(u"label_111")
        sizePolicy1.setHeightForWidth(self.label_111.sizePolicy().hasHeightForWidth())
        self.label_111.setSizePolicy(sizePolicy1)
        self.label_111.setMinimumSize(QSize(350, 0))
        self.label_111.setWordWrap(False)

        self.formLayout_6.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_111)

        self.spinBox_clk_5 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_5.setObjectName(u"spinBox_clk_5")
        self.spinBox_clk_5.setMinimum(0)
        self.spinBox_clk_5.setMaximum(65535)
        self.spinBox_clk_5.setValue(0)

        self.formLayout_6.setWidget(5, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_5)

        self.label_110 = QLabel(self.formGroupBox_2)
        self.label_110.setObjectName(u"label_110")
        sizePolicy1.setHeightForWidth(self.label_110.sizePolicy().hasHeightForWidth())
        self.label_110.setSizePolicy(sizePolicy1)
        self.label_110.setMinimumSize(QSize(350, 0))
        self.label_110.setWordWrap(False)

        self.formLayout_6.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_110)

        self.spinBox_clk_6 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_6.setObjectName(u"spinBox_clk_6")
        self.spinBox_clk_6.setMinimum(0)
        self.spinBox_clk_6.setMaximum(65535)
        self.spinBox_clk_6.setValue(0)

        self.formLayout_6.setWidget(6, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_6)

        self.label_112 = QLabel(self.formGroupBox_2)
        self.label_112.setObjectName(u"label_112")
        sizePolicy1.setHeightForWidth(self.label_112.sizePolicy().hasHeightForWidth())
        self.label_112.setSizePolicy(sizePolicy1)
        self.label_112.setMinimumSize(QSize(350, 0))
        self.label_112.setWordWrap(False)

        self.formLayout_6.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_112)

        self.spinBox_clk_7 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_7.setObjectName(u"spinBox_clk_7")
        self.spinBox_clk_7.setMinimum(0)
        self.spinBox_clk_7.setMaximum(65535)
        self.spinBox_clk_7.setValue(0)

        self.formLayout_6.setWidget(7, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_7)

        self.label_109 = QLabel(self.formGroupBox_2)
        self.label_109.setObjectName(u"label_109")
        sizePolicy1.setHeightForWidth(self.label_109.sizePolicy().hasHeightForWidth())
        self.label_109.setSizePolicy(sizePolicy1)
        self.label_109.setMinimumSize(QSize(350, 0))
        self.label_109.setWordWrap(False)

        self.formLayout_6.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_109)

        self.spinBox_clk_8 = QSpinBox(self.formGroupBox_2)
        self.spinBox_clk_8.setObjectName(u"spinBox_clk_8")
        self.spinBox_clk_8.setMinimum(0)
        self.spinBox_clk_8.setMaximum(65535)
        self.spinBox_clk_8.setValue(0)

        self.formLayout_6.setWidget(8, QFormLayout.ItemRole.FieldRole, self.spinBox_clk_8)


        self.horizontalLayout_19.addWidget(self.formGroupBox_2)

        self.tabWidget_2.addTab(self.tab_9, "")
        self.tab_10 = QWidget()
        self.tab_10.setObjectName(u"tab_10")
        self.horizontalLayout_20 = QHBoxLayout(self.tab_10)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.scrollArea_2 = QScrollArea(self.tab_10)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setMaximumSize(QSize(16777215, 600))
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 497, 440))
        self.horizontalLayout_4 = QHBoxLayout(self.scrollAreaWidgetContents_2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.formGroupBox_3 = QGroupBox(self.scrollAreaWidgetContents_2)
        self.formGroupBox_3.setObjectName(u"formGroupBox_3")
        sizePolicy2.setHeightForWidth(self.formGroupBox_3.sizePolicy().hasHeightForWidth())
        self.formGroupBox_3.setSizePolicy(sizePolicy2)
        self.formLayout_7 = QFormLayout(self.formGroupBox_3)
        self.formLayout_7.setObjectName(u"formLayout_7")
        self.formLayout_7.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        self.formLayout_7.setVerticalSpacing(2)
        self.label_113 = QLabel(self.formGroupBox_3)
        self.label_113.setObjectName(u"label_113")
        sizePolicy1.setHeightForWidth(self.label_113.sizePolicy().hasHeightForWidth())
        self.label_113.setSizePolicy(sizePolicy1)
        self.label_113.setMinimumSize(QSize(350, 0))
        self.label_113.setWordWrap(False)

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_113)

        self.lineEdit_ms_0 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_0.setObjectName(u"lineEdit_ms_0")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_0.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_0.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_0)

        self.label_114 = QLabel(self.formGroupBox_3)
        self.label_114.setObjectName(u"label_114")
        sizePolicy1.setHeightForWidth(self.label_114.sizePolicy().hasHeightForWidth())
        self.label_114.setSizePolicy(sizePolicy1)
        self.label_114.setMinimumSize(QSize(300, 0))
        self.label_114.setWordWrap(False)

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_114)

        self.lineEdit_ms_1 = HexLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_1.setObjectName(u"lineEdit_ms_1")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_1.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_1.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_1)

        self.checkBox_ms_0 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_0.setObjectName(u"checkBox_ms_0")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_0.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_0.setSizePolicy(sizePolicy1)
        self.checkBox_ms_0.setMinimumSize(QSize(200, 0))

        self.formLayout_7.setWidget(2, QFormLayout.ItemRole.LabelRole, self.checkBox_ms_0)

        self.label_115 = QLabel(self.formGroupBox_3)
        self.label_115.setObjectName(u"label_115")
        sizePolicy1.setHeightForWidth(self.label_115.sizePolicy().hasHeightForWidth())
        self.label_115.setSizePolicy(sizePolicy1)
        self.label_115.setMinimumSize(QSize(300, 0))
        self.label_115.setWordWrap(False)

        self.formLayout_7.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_115)

        self.comboBox_ms_0 = QComboBox(self.formGroupBox_3)
        self.comboBox_ms_0.addItem("")
        self.comboBox_ms_0.addItem("")
        self.comboBox_ms_0.setObjectName(u"comboBox_ms_0")
        sizePolicy1.setHeightForWidth(self.comboBox_ms_0.sizePolicy().hasHeightForWidth())
        self.comboBox_ms_0.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(3, QFormLayout.ItemRole.FieldRole, self.comboBox_ms_0)

        self.label_116 = QLabel(self.formGroupBox_3)
        self.label_116.setObjectName(u"label_116")
        sizePolicy1.setHeightForWidth(self.label_116.sizePolicy().hasHeightForWidth())
        self.label_116.setSizePolicy(sizePolicy1)
        self.label_116.setMinimumSize(QSize(300, 0))
        self.label_116.setWordWrap(False)

        self.formLayout_7.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_116)

        self.lineEdit_ms_2 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_2.setObjectName(u"lineEdit_ms_2")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_2.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_2.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_2)

        self.label_117 = QLabel(self.formGroupBox_3)
        self.label_117.setObjectName(u"label_117")
        sizePolicy1.setHeightForWidth(self.label_117.sizePolicy().hasHeightForWidth())
        self.label_117.setSizePolicy(sizePolicy1)
        self.label_117.setMinimumSize(QSize(300, 0))
        self.label_117.setWordWrap(False)

        self.formLayout_7.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_117)

        self.lineEdit_ms_3 = HexLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_3.setObjectName(u"lineEdit_ms_3")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_3.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_3.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_3)

        self.checkBox_ms_1 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_1.setObjectName(u"checkBox_ms_1")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_1.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_1.setSizePolicy(sizePolicy1)
        self.checkBox_ms_1.setMinimumSize(QSize(200, 0))

        self.formLayout_7.setWidget(6, QFormLayout.ItemRole.LabelRole, self.checkBox_ms_1)

        self.label_118 = QLabel(self.formGroupBox_3)
        self.label_118.setObjectName(u"label_118")
        sizePolicy1.setHeightForWidth(self.label_118.sizePolicy().hasHeightForWidth())
        self.label_118.setSizePolicy(sizePolicy1)
        self.label_118.setMinimumSize(QSize(300, 0))
        self.label_118.setWordWrap(False)

        self.formLayout_7.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_118)

        self.comboBox_ms_1 = QComboBox(self.formGroupBox_3)
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.addItem("")
        self.comboBox_ms_1.setObjectName(u"comboBox_ms_1")
        sizePolicy1.setHeightForWidth(self.comboBox_ms_1.sizePolicy().hasHeightForWidth())
        self.comboBox_ms_1.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(7, QFormLayout.ItemRole.FieldRole, self.comboBox_ms_1)

        self.label_119 = QLabel(self.formGroupBox_3)
        self.label_119.setObjectName(u"label_119")
        sizePolicy1.setHeightForWidth(self.label_119.sizePolicy().hasHeightForWidth())
        self.label_119.setSizePolicy(sizePolicy1)
        self.label_119.setMinimumSize(QSize(300, 0))
        self.label_119.setWordWrap(False)

        self.formLayout_7.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_119)

        self.lineEdit_ms_4 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_4.setObjectName(u"lineEdit_ms_4")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_4.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_4.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(8, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_4)

        self.label_120 = QLabel(self.formGroupBox_3)
        self.label_120.setObjectName(u"label_120")
        sizePolicy1.setHeightForWidth(self.label_120.sizePolicy().hasHeightForWidth())
        self.label_120.setSizePolicy(sizePolicy1)
        self.label_120.setMinimumSize(QSize(300, 0))
        self.label_120.setWordWrap(False)

        self.formLayout_7.setWidget(9, QFormLayout.ItemRole.LabelRole, self.label_120)

        self.lineEdit_ms_5 = HexLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_5.setObjectName(u"lineEdit_ms_5")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_5.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_5.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(9, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_5)

        self.checkBox_ms_2 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_2.setObjectName(u"checkBox_ms_2")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_2.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_2.setSizePolicy(sizePolicy1)
        self.checkBox_ms_2.setMinimumSize(QSize(200, 0))

        self.formLayout_7.setWidget(10, QFormLayout.ItemRole.LabelRole, self.checkBox_ms_2)

        self.label_121 = QLabel(self.formGroupBox_3)
        self.label_121.setObjectName(u"label_121")
        sizePolicy1.setHeightForWidth(self.label_121.sizePolicy().hasHeightForWidth())
        self.label_121.setSizePolicy(sizePolicy1)
        self.label_121.setMinimumSize(QSize(300, 0))
        self.label_121.setWordWrap(False)

        self.formLayout_7.setWidget(11, QFormLayout.ItemRole.LabelRole, self.label_121)

        self.comboBox_ms_2 = QComboBox(self.formGroupBox_3)
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.addItem("")
        self.comboBox_ms_2.setObjectName(u"comboBox_ms_2")
        sizePolicy1.setHeightForWidth(self.comboBox_ms_2.sizePolicy().hasHeightForWidth())
        self.comboBox_ms_2.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(11, QFormLayout.ItemRole.FieldRole, self.comboBox_ms_2)

        self.label_122 = QLabel(self.formGroupBox_3)
        self.label_122.setObjectName(u"label_122")
        sizePolicy1.setHeightForWidth(self.label_122.sizePolicy().hasHeightForWidth())
        self.label_122.setSizePolicy(sizePolicy1)
        self.label_122.setMinimumSize(QSize(300, 0))
        self.label_122.setWordWrap(False)

        self.formLayout_7.setWidget(12, QFormLayout.ItemRole.LabelRole, self.label_122)

        self.lineEdit_ms_6 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_6.setObjectName(u"lineEdit_ms_6")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_6.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_6.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(12, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_6)

        self.label_123 = QLabel(self.formGroupBox_3)
        self.label_123.setObjectName(u"label_123")
        sizePolicy1.setHeightForWidth(self.label_123.sizePolicy().hasHeightForWidth())
        self.label_123.setSizePolicy(sizePolicy1)
        self.label_123.setMinimumSize(QSize(300, 0))
        self.label_123.setWordWrap(False)

        self.formLayout_7.setWidget(13, QFormLayout.ItemRole.LabelRole, self.label_123)

        self.lineEdit_ms_7 = HexLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_7.setObjectName(u"lineEdit_ms_7")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_7.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_7.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(13, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_7)

        self.checkBox_ms_3 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_3.setObjectName(u"checkBox_ms_3")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_3.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_3.setSizePolicy(sizePolicy1)
        self.checkBox_ms_3.setMinimumSize(QSize(200, 0))

        self.formLayout_7.setWidget(14, QFormLayout.ItemRole.LabelRole, self.checkBox_ms_3)

        self.label_124 = QLabel(self.formGroupBox_3)
        self.label_124.setObjectName(u"label_124")
        sizePolicy1.setHeightForWidth(self.label_124.sizePolicy().hasHeightForWidth())
        self.label_124.setSizePolicy(sizePolicy1)
        self.label_124.setMinimumSize(QSize(300, 0))
        self.label_124.setWordWrap(False)

        self.formLayout_7.setWidget(15, QFormLayout.ItemRole.LabelRole, self.label_124)

        self.comboBox_ms_3 = QComboBox(self.formGroupBox_3)
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.addItem("")
        self.comboBox_ms_3.setObjectName(u"comboBox_ms_3")
        sizePolicy1.setHeightForWidth(self.comboBox_ms_3.sizePolicy().hasHeightForWidth())
        self.comboBox_ms_3.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(15, QFormLayout.ItemRole.FieldRole, self.comboBox_ms_3)

        self.label_125 = QLabel(self.formGroupBox_3)
        self.label_125.setObjectName(u"label_125")
        sizePolicy1.setHeightForWidth(self.label_125.sizePolicy().hasHeightForWidth())
        self.label_125.setSizePolicy(sizePolicy1)
        self.label_125.setMinimumSize(QSize(300, 0))
        self.label_125.setWordWrap(False)

        self.formLayout_7.setWidget(16, QFormLayout.ItemRole.LabelRole, self.label_125)

        self.lineEdit_ms_8 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_8.setObjectName(u"lineEdit_ms_8")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_8.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_8.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(16, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_8)

        self.label_126 = QLabel(self.formGroupBox_3)
        self.label_126.setObjectName(u"label_126")
        sizePolicy1.setHeightForWidth(self.label_126.sizePolicy().hasHeightForWidth())
        self.label_126.setSizePolicy(sizePolicy1)
        self.label_126.setMinimumSize(QSize(300, 0))
        self.label_126.setWordWrap(False)

        self.formLayout_7.setWidget(17, QFormLayout.ItemRole.LabelRole, self.label_126)

        self.lineEdit_ms_9 = HexLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_9.setObjectName(u"lineEdit_ms_9")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_9.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_9.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(17, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_9)

        self.checkBox_ms_4 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_4.setObjectName(u"checkBox_ms_4")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_4.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_4.setSizePolicy(sizePolicy1)
        self.checkBox_ms_4.setMinimumSize(QSize(200, 0))

        self.formLayout_7.setWidget(18, QFormLayout.ItemRole.LabelRole, self.checkBox_ms_4)

        self.checkBox_ms_5 = QCheckBox(self.formGroupBox_3)
        self.checkBox_ms_5.setObjectName(u"checkBox_ms_5")
        sizePolicy1.setHeightForWidth(self.checkBox_ms_5.sizePolicy().hasHeightForWidth())
        self.checkBox_ms_5.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(18, QFormLayout.ItemRole.FieldRole, self.checkBox_ms_5)

        self.label_127 = QLabel(self.formGroupBox_3)
        self.label_127.setObjectName(u"label_127")
        sizePolicy1.setHeightForWidth(self.label_127.sizePolicy().hasHeightForWidth())
        self.label_127.setSizePolicy(sizePolicy1)
        self.label_127.setMinimumSize(QSize(300, 0))
        self.label_127.setWordWrap(False)

        self.formLayout_7.setWidget(19, QFormLayout.ItemRole.LabelRole, self.label_127)

        self.comboBox_ms_4 = QComboBox(self.formGroupBox_3)
        self.comboBox_ms_4.addItem("")
        self.comboBox_ms_4.addItem("")
        self.comboBox_ms_4.addItem("")
        self.comboBox_ms_4.addItem("")
        self.comboBox_ms_4.setObjectName(u"comboBox_ms_4")
        sizePolicy1.setHeightForWidth(self.comboBox_ms_4.sizePolicy().hasHeightForWidth())
        self.comboBox_ms_4.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(19, QFormLayout.ItemRole.FieldRole, self.comboBox_ms_4)

        self.label_128 = QLabel(self.formGroupBox_3)
        self.label_128.setObjectName(u"label_128")
        sizePolicy1.setHeightForWidth(self.label_128.sizePolicy().hasHeightForWidth())
        self.label_128.setSizePolicy(sizePolicy1)
        self.label_128.setMinimumSize(QSize(300, 0))
        self.label_128.setWordWrap(False)

        self.formLayout_7.setWidget(20, QFormLayout.ItemRole.LabelRole, self.label_128)

        self.lineEdit_ms_10 = VersionLineEdit(self.formGroupBox_3)
        self.lineEdit_ms_10.setObjectName(u"lineEdit_ms_10")
        sizePolicy1.setHeightForWidth(self.lineEdit_ms_10.sizePolicy().hasHeightForWidth())
        self.lineEdit_ms_10.setSizePolicy(sizePolicy1)

        self.formLayout_7.setWidget(20, QFormLayout.ItemRole.FieldRole, self.lineEdit_ms_10)


        self.horizontalLayout_4.addWidget(self.formGroupBox_3)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.horizontalLayout_20.addWidget(self.scrollArea_2)

        self.tabWidget_2.addTab(self.tab_10, "")
        self.tab_11 = QWidget()
        self.tab_11.setObjectName(u"tab_11")
        self.horizontalLayout_21 = QHBoxLayout(self.tab_11)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.formGroupBox_4 = QGroupBox(self.tab_11)
        self.formGroupBox_4.setObjectName(u"formGroupBox_4")
        sizePolicy2.setHeightForWidth(self.formGroupBox_4.sizePolicy().hasHeightForWidth())
        self.formGroupBox_4.setSizePolicy(sizePolicy2)
        self.formLayout_8 = QFormLayout(self.formGroupBox_4)
        self.formLayout_8.setObjectName(u"formLayout_8")
        self.label_129 = QLabel(self.formGroupBox_4)
        self.label_129.setObjectName(u"label_129")
        sizePolicy1.setHeightForWidth(self.label_129.sizePolicy().hasHeightForWidth())
        self.label_129.setSizePolicy(sizePolicy1)
        self.label_129.setMinimumSize(QSize(350, 0))
        self.label_129.setWordWrap(False)

        self.formLayout_8.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_129)

        self.comboBox_mi_0 = QComboBox(self.formGroupBox_4)
        self.comboBox_mi_0.addItem("")
        self.comboBox_mi_0.addItem("")
        self.comboBox_mi_0.setObjectName(u"comboBox_mi_0")

        self.formLayout_8.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboBox_mi_0)

        self.label_130 = QLabel(self.formGroupBox_4)
        self.label_130.setObjectName(u"label_130")
        sizePolicy1.setHeightForWidth(self.label_130.sizePolicy().hasHeightForWidth())
        self.label_130.setSizePolicy(sizePolicy1)
        self.label_130.setMinimumSize(QSize(300, 0))
        self.label_130.setWordWrap(False)

        self.formLayout_8.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_130)

        self.spinBox_mi_0 = QSpinBox(self.formGroupBox_4)
        self.spinBox_mi_0.setObjectName(u"spinBox_mi_0")
        self.spinBox_mi_0.setMinimum(1)
        self.spinBox_mi_0.setMaximum(8)

        self.formLayout_8.setWidget(1, QFormLayout.ItemRole.FieldRole, self.spinBox_mi_0)

        self.label_131 = QLabel(self.formGroupBox_4)
        self.label_131.setObjectName(u"label_131")
        sizePolicy1.setHeightForWidth(self.label_131.sizePolicy().hasHeightForWidth())
        self.label_131.setSizePolicy(sizePolicy1)
        self.label_131.setMinimumSize(QSize(300, 0))
        self.label_131.setWordWrap(False)

        self.formLayout_8.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_131)

        self.comboBox_mi_1 = QComboBox(self.formGroupBox_4)
        self.comboBox_mi_1.addItem("")
        self.comboBox_mi_1.addItem("")
        self.comboBox_mi_1.addItem("")
        self.comboBox_mi_1.addItem("")
        self.comboBox_mi_1.setObjectName(u"comboBox_mi_1")

        self.formLayout_8.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboBox_mi_1)

        self.label_132 = QLabel(self.formGroupBox_4)
        self.label_132.setObjectName(u"label_132")
        sizePolicy1.setHeightForWidth(self.label_132.sizePolicy().hasHeightForWidth())
        self.label_132.setSizePolicy(sizePolicy1)
        self.label_132.setMinimumSize(QSize(300, 0))
        self.label_132.setWordWrap(False)

        self.formLayout_8.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_132)

        self.comboBox_mi_2 = QComboBox(self.formGroupBox_4)
        self.comboBox_mi_2.addItem("")
        self.comboBox_mi_2.addItem("")
        self.comboBox_mi_2.addItem("")
        self.comboBox_mi_2.setObjectName(u"comboBox_mi_2")

        self.formLayout_8.setWidget(3, QFormLayout.ItemRole.FieldRole, self.comboBox_mi_2)

        self.label_133 = QLabel(self.formGroupBox_4)
        self.label_133.setObjectName(u"label_133")
        sizePolicy1.setHeightForWidth(self.label_133.sizePolicy().hasHeightForWidth())
        self.label_133.setSizePolicy(sizePolicy1)
        self.label_133.setMinimumSize(QSize(300, 0))
        self.label_133.setWordWrap(False)

        self.formLayout_8.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_133)

        self.comboBox_mi_3 = QComboBox(self.formGroupBox_4)
        self.comboBox_mi_3.addItem("")
        self.comboBox_mi_3.addItem("")
        self.comboBox_mi_3.addItem("")
        self.comboBox_mi_3.addItem("")
        self.comboBox_mi_3.setObjectName(u"comboBox_mi_3")

        self.formLayout_8.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboBox_mi_3)

        self.label_134 = QLabel(self.formGroupBox_4)
        self.label_134.setObjectName(u"label_134")
        sizePolicy1.setHeightForWidth(self.label_134.sizePolicy().hasHeightForWidth())
        self.label_134.setSizePolicy(sizePolicy1)
        self.label_134.setMinimumSize(QSize(300, 0))
        self.label_134.setWordWrap(False)

        self.formLayout_8.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_134)

        self.lineEdit_mi_0 = HexLineEdit(self.formGroupBox_4)
        self.lineEdit_mi_0.setObjectName(u"lineEdit_mi_0")

        self.formLayout_8.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lineEdit_mi_0)

        self.label_135 = QLabel(self.formGroupBox_4)
        self.label_135.setObjectName(u"label_135")
        sizePolicy1.setHeightForWidth(self.label_135.sizePolicy().hasHeightForWidth())
        self.label_135.setSizePolicy(sizePolicy1)
        self.label_135.setMinimumSize(QSize(300, 0))
        self.label_135.setWordWrap(False)

        self.formLayout_8.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_135)

        self.spinBox_mi_1 = TwoDigitHexSpinBox(self.formGroupBox_4)
        self.spinBox_mi_1.setObjectName(u"spinBox_mi_1")
        self.spinBox_mi_1.setMaximum(255)
        self.spinBox_mi_1.setDisplayIntegerBase(16)

        self.formLayout_8.setWidget(6, QFormLayout.ItemRole.FieldRole, self.spinBox_mi_1)

        self.label_136 = QLabel(self.formGroupBox_4)
        self.label_136.setObjectName(u"label_136")
        sizePolicy1.setHeightForWidth(self.label_136.sizePolicy().hasHeightForWidth())
        self.label_136.setSizePolicy(sizePolicy1)
        self.label_136.setMinimumSize(QSize(300, 0))
        self.label_136.setWordWrap(False)

        self.formLayout_8.setWidget(7, QFormLayout.ItemRole.LabelRole, self.label_136)

        self.dateEdit_mi_0 = QDateEdit(self.formGroupBox_4)
        self.dateEdit_mi_0.setObjectName(u"dateEdit_mi_0")
        self.dateEdit_mi_0.setDateTime(QDateTime(QDate(2000, 1, 7), QTime(0, 0, 0)))
        self.dateEdit_mi_0.setMinimumDateTime(QDateTime(QDate(2000, 1, 7), QTime(0, 0, 0)))
        self.dateEdit_mi_0.setCurrentSection(QDateTimeEdit.YearSection)

        self.formLayout_8.setWidget(7, QFormLayout.ItemRole.FieldRole, self.dateEdit_mi_0)

        self.label_137 = QLabel(self.formGroupBox_4)
        self.label_137.setObjectName(u"label_137")
        sizePolicy1.setHeightForWidth(self.label_137.sizePolicy().hasHeightForWidth())
        self.label_137.setSizePolicy(sizePolicy1)
        self.label_137.setMinimumSize(QSize(300, 0))
        self.label_137.setWordWrap(False)

        self.formLayout_8.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_137)

        self.lineEdit_mi_1 = EightDigitHexLineEdit(self.formGroupBox_4)
        self.lineEdit_mi_1.setObjectName(u"lineEdit_mi_1")

        self.formLayout_8.setWidget(8, QFormLayout.ItemRole.FieldRole, self.lineEdit_mi_1)

        self.label_138 = QLabel(self.formGroupBox_4)
        self.label_138.setObjectName(u"label_138")
        sizePolicy1.setHeightForWidth(self.label_138.sizePolicy().hasHeightForWidth())
        self.label_138.setSizePolicy(sizePolicy1)
        self.label_138.setMinimumSize(QSize(300, 0))
        self.label_138.setWordWrap(False)

        self.formLayout_8.setWidget(9, QFormLayout.ItemRole.LabelRole, self.label_138)

        self.lineEdit_mi_2 = QLineEdit(self.formGroupBox_4)
        self.lineEdit_mi_2.setObjectName(u"lineEdit_mi_2")
        self.lineEdit_mi_2.setMaxLength(30)

        self.formLayout_8.setWidget(9, QFormLayout.ItemRole.FieldRole, self.lineEdit_mi_2)

        self.label_139 = QLabel(self.formGroupBox_4)
        self.label_139.setObjectName(u"label_139")
        sizePolicy1.setHeightForWidth(self.label_139.sizePolicy().hasHeightForWidth())
        self.label_139.setSizePolicy(sizePolicy1)
        self.label_139.setMinimumSize(QSize(300, 0))
        self.label_139.setWordWrap(False)

        self.formLayout_8.setWidget(10, QFormLayout.ItemRole.LabelRole, self.label_139)

        self.spinBox_mi_2 = TwoDigitHexSpinBox(self.formGroupBox_4)
        self.spinBox_mi_2.setObjectName(u"spinBox_mi_2")
        self.spinBox_mi_2.setMaximum(255)
        self.spinBox_mi_2.setDisplayIntegerBase(16)

        self.formLayout_8.setWidget(10, QFormLayout.ItemRole.FieldRole, self.spinBox_mi_2)

        self.label_140 = QLabel(self.formGroupBox_4)
        self.label_140.setObjectName(u"label_140")
        sizePolicy1.setHeightForWidth(self.label_140.sizePolicy().hasHeightForWidth())
        self.label_140.setSizePolicy(sizePolicy1)
        self.label_140.setMinimumSize(QSize(300, 0))
        self.label_140.setWordWrap(False)

        self.formLayout_8.setWidget(11, QFormLayout.ItemRole.LabelRole, self.label_140)

        self.lineEdit_mi_3 = HexLineEdit(self.formGroupBox_4)
        self.lineEdit_mi_3.setObjectName(u"lineEdit_mi_3")

        self.formLayout_8.setWidget(11, QFormLayout.ItemRole.FieldRole, self.lineEdit_mi_3)


        self.horizontalLayout_21.addWidget(self.formGroupBox_4)

        self.tabWidget_2.addTab(self.tab_11, "")

        self.verticalLayout_11.addWidget(self.tabWidget_2)

        self.verticalLayout_11.setStretch(1, 4)

        self.horizontalLayout_17.addWidget(self.widget)

        self.horizontalLayout_17.setStretch(0, 4)
        self.horizontalLayout_17.setStretch(1, 6)

        self.verticalLayout_12.addWidget(self.SPD_MainWidget)

        self.main_tab.addTab(self.tab_spd, "")
        self.tab_aprom = QWidget()
        self.tab_aprom.setObjectName(u"tab_aprom")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.tab_aprom.sizePolicy().hasHeightForWidth())
        self.tab_aprom.setSizePolicy(sizePolicy3)
        self.verticalLayout = QVBoxLayout(self.tab_aprom)
        self.verticalLayout.setSpacing(2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(4, 4, 4, 4)
        self.groupBox_3 = QGroupBox(self.tab_aprom)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setMinimumSize(QSize(0, 120))
        self.groupBox_3.setMaximumSize(QSize(16777215, 120))
        self.verticalLayout_18 = QVBoxLayout(self.groupBox_3)
        self.verticalLayout_18.setSpacing(2)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(4, 4, 4, 4)
        self.File_Layout_4 = QWidget(self.groupBox_3)
        self.File_Layout_4.setObjectName(u"File_Layout_4")
        self.File_Layout_4.setMinimumSize(QSize(0, 0))
        self.horizontalLayout_28 = QHBoxLayout(self.File_Layout_4)
        self.horizontalLayout_28.setSpacing(12)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(24, 0, 24, 0)
        self.label_144 = QLabel(self.File_Layout_4)
        self.label_144.setObjectName(u"label_144")
        self.label_144.setMinimumSize(QSize(0, 0))
        self.label_144.setMargin(0)
        self.label_144.setIndent(4)

        self.horizontalLayout_28.addWidget(self.label_144)

        self.lineEdit_ap = QLineEdit(self.File_Layout_4)
        self.lineEdit_ap.setObjectName(u"lineEdit_ap")

        self.horizontalLayout_28.addWidget(self.lineEdit_ap)

        self.horizontalSpacer_28 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_28.addItem(self.horizontalSpacer_28)

        self.btn_ap = QPushButton(self.File_Layout_4)
        self.btn_ap.setObjectName(u"btn_ap")
        self.btn_ap.setMinimumSize(QSize(0, 0))
        self.btn_ap.setMaximumSize(QSize(160, 16777215))

        self.horizontalLayout_28.addWidget(self.btn_ap)


        self.verticalLayout_18.addWidget(self.File_Layout_4)

        self.File_APROM_Info = QWidget(self.groupBox_3)
        self.File_APROM_Info.setObjectName(u"File_APROM_Info")
        self.File_APROM_Info.setMinimumSize(QSize(0, 0))
        self.File_APROM_Info.setMaximumSize(QSize(16777215, 60))
        self.horizontalLayout_29 = QHBoxLayout(self.File_APROM_Info)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(24, 0, 24, 0)
        self.horizontalSpacer_29 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_29.addItem(self.horizontalSpacer_29)

        self.label_file_size = QLabel(self.File_APROM_Info)
        self.label_file_size.setObjectName(u"label_file_size")
        self.label_file_size.setMaximumSize(QSize(300, 16777215))
        self.label_file_size.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label_file_size.setIndent(8)

        self.horizontalLayout_29.addWidget(self.label_file_size)

        self.label_file_checksum = QLabel(self.File_APROM_Info)
        self.label_file_checksum.setObjectName(u"label_file_checksum")
        self.label_file_checksum.setMaximumSize(QSize(300, 16777215))
        self.label_file_checksum.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label_file_checksum.setIndent(4)

        self.horizontalLayout_29.addWidget(self.label_file_checksum)

        self.horizontalSpacer_30 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_29.addItem(self.horizontalSpacer_30)


        self.verticalLayout_18.addWidget(self.File_APROM_Info)


        self.verticalLayout.addWidget(self.groupBox_3)

        self.groupBox_4 = QGroupBox(self.tab_aprom)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.groupBox_4.setMinimumSize(QSize(0, 120))
        self.groupBox_4.setMaximumSize(QSize(16777215, 120))
        self.verticalLayout_17 = QVBoxLayout(self.groupBox_4)
        self.verticalLayout_17.setSpacing(2)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(4, 4, 4, 4)
        self.Layout_Select_3 = QWidget(self.groupBox_4)
        self.Layout_Select_3.setObjectName(u"Layout_Select_3")
        self.Layout_Select_3.setMinimumSize(QSize(0, 0))
        self.Slot_Select_Layout_3 = QHBoxLayout(self.Layout_Select_3)
        self.Slot_Select_Layout_3.setSpacing(4)
        self.Slot_Select_Layout_3.setObjectName(u"Slot_Select_Layout_3")
        self.Slot_Select_Layout_3.setContentsMargins(24, 0, 24, 0)
        self.label_145 = QLabel(self.Layout_Select_3)
        self.label_145.setObjectName(u"label_145")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.label_145.sizePolicy().hasHeightForWidth())
        self.label_145.setSizePolicy(sizePolicy4)
        self.label_145.setMinimumSize(QSize(120, 0))
        self.label_145.setMaximumSize(QSize(16777215, 16777215))
        self.label_145.setMargin(0)
        self.label_145.setIndent(-1)

        self.Slot_Select_Layout_3.addWidget(self.label_145)

        self.checkBox2_slot_0 = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_0.setObjectName(u"checkBox2_slot_0")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_0.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_0.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_0.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_0.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_0)

        self.checkBox2_slot_1 = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_1.setObjectName(u"checkBox2_slot_1")
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_1.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_1.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_1.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_1.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_1)

        self.checkBox2_slot_2 = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_2.setObjectName(u"checkBox2_slot_2")
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_2.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_2.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_2.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_2.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_2)

        self.checkBox2_slot_3 = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_3.setObjectName(u"checkBox2_slot_3")
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_3.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_3.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_3.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_3.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_3)

        self.checkBox2_slot_4 = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_4.setObjectName(u"checkBox2_slot_4")
        self.checkBox2_slot_4.setEnabled(True)
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_4.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_4.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_4.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_4.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_4)

        self.checkBox2_slot_all = QCheckBox(self.Layout_Select_3)
        self.checkBox2_slot_all.setObjectName(u"checkBox2_slot_all")
        sizePolicy5.setHeightForWidth(self.checkBox2_slot_all.sizePolicy().hasHeightForWidth())
        self.checkBox2_slot_all.setSizePolicy(sizePolicy5)
        self.checkBox2_slot_all.setMinimumSize(QSize(0, 0))
        self.checkBox2_slot_all.setMaximumSize(QSize(16777215, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.checkBox2_slot_all)

        self.btn_program_ap = QPushButton(self.Layout_Select_3)
        self.btn_program_ap.setObjectName(u"btn_program_ap")
        sizePolicy3.setHeightForWidth(self.btn_program_ap.sizePolicy().hasHeightForWidth())
        self.btn_program_ap.setSizePolicy(sizePolicy3)
        self.btn_program_ap.setMaximumSize(QSize(120, 16777215))

        self.Slot_Select_Layout_3.addWidget(self.btn_program_ap)

        self.Slot_Select_Layout_3.setStretch(1, 1)
        self.Slot_Select_Layout_3.setStretch(2, 1)
        self.Slot_Select_Layout_3.setStretch(3, 1)
        self.Slot_Select_Layout_3.setStretch(4, 1)
        self.Slot_Select_Layout_3.setStretch(5, 1)
        self.Slot_Select_Layout_3.setStretch(6, 1)

        self.verticalLayout_17.addWidget(self.Layout_Select_3)

        self.Layout_Bar = QWidget(self.groupBox_4)
        self.Layout_Bar.setObjectName(u"Layout_Bar")
        self.Layout_Bar.setMinimumSize(QSize(0, 0))
        self.horizontalLayout_30 = QHBoxLayout(self.Layout_Bar)
        self.horizontalLayout_30.setSpacing(4)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(24, 0, 24, 0)
        self.label_progress_state = QLabel(self.Layout_Bar)
        self.label_progress_state.setObjectName(u"label_progress_state")
        self.label_progress_state.setMinimumSize(QSize(120, 0))

        self.horizontalLayout_30.addWidget(self.label_progress_state)

        self.progressBar = QProgressBar(self.Layout_Bar)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setValue(0)

        self.horizontalLayout_30.addWidget(self.progressBar)


        self.verticalLayout_17.addWidget(self.Layout_Bar)

        self.verticalLayout_17.setStretch(0, 1)
        self.verticalLayout_17.setStretch(1, 1)

        self.verticalLayout.addWidget(self.groupBox_4)

        self.InfoGroupBox = QGroupBox(self.tab_aprom)
        self.InfoGroupBox.setObjectName(u"InfoGroupBox")
        sizePolicy5.setHeightForWidth(self.InfoGroupBox.sizePolicy().hasHeightForWidth())
        self.InfoGroupBox.setSizePolicy(sizePolicy5)
        self.InfoGroupBox.setMinimumSize(QSize(0, 200))
        self.InfoGroupBox.setMaximumSize(QSize(16777215, 200))
        self.InfoGroupBox.setStyleSheet(u"QGroupBox{ font-weight: bold; }")
        self.horizontalLayout_2 = QHBoxLayout(self.InfoGroupBox)
        self.horizontalLayout_2.setSpacing(2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(4, 4, 4, 4)
        self.Slot_0_2 = QFrame(self.InfoGroupBox)
        self.Slot_0_2.setObjectName(u"Slot_0_2")
        self.Slot_0_2.setMinimumSize(QSize(0, 160))
        self.Slot_0_2.setStyleSheet(u".QFrame { border: 2px solid gray; }")
        self.verticalLayout_5 = QVBoxLayout(self.Slot_0_2)
        self.verticalLayout_5.setSpacing(2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(4, 4, 4, 4)
        self.label_5 = QLabel(self.Slot_0_2)
        self.label_5.setObjectName(u"label_5")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_5.setFont(font)
        self.label_5.setIndent(4)

        self.verticalLayout_5.addWidget(self.label_5)

        self.label_slot_0 = QLabel(self.Slot_0_2)
        self.label_slot_0.setObjectName(u"label_slot_0")
        self.label_slot_0.setIndent(4)

        self.verticalLayout_5.addWidget(self.label_slot_0)

        self.label_slot_0_rom = QLabel(self.Slot_0_2)
        self.label_slot_0_rom.setObjectName(u"label_slot_0_rom")
        self.label_slot_0_rom.setIndent(4)

        self.verticalLayout_5.addWidget(self.label_slot_0_rom)

        self.label_slot_0_fw = QLabel(self.Slot_0_2)
        self.label_slot_0_fw.setObjectName(u"label_slot_0_fw")
        self.label_slot_0_fw.setIndent(4)

        self.verticalLayout_5.addWidget(self.label_slot_0_fw)

        self.label_slot_0_info = QLabel(self.Slot_0_2)
        self.label_slot_0_info.setObjectName(u"label_slot_0_info")
        self.label_slot_0_info.setIndent(4)

        self.verticalLayout_5.addWidget(self.label_slot_0_info)


        self.horizontalLayout_2.addWidget(self.Slot_0_2)

        self.Slot_1_2 = QFrame(self.InfoGroupBox)
        self.Slot_1_2.setObjectName(u"Slot_1_2")
        self.Slot_1_2.setMinimumSize(QSize(0, 160))
        self.Slot_1_2.setStyleSheet(u".QFrame { border: 2px solid gray; }")
        self.Slot_1_2.setFrameShape(QFrame.NoFrame)
        self.Slot_1_2.setFrameShadow(QFrame.Plain)
        self.verticalLayout_14 = QVBoxLayout(self.Slot_1_2)
        self.verticalLayout_14.setSpacing(2)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(4, 4, 4, 4)
        self.label_16 = QLabel(self.Slot_1_2)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font)
        self.label_16.setIndent(4)

        self.verticalLayout_14.addWidget(self.label_16)

        self.label_slot_1 = QLabel(self.Slot_1_2)
        self.label_slot_1.setObjectName(u"label_slot_1")
        self.label_slot_1.setMinimumSize(QSize(0, 0))
        self.label_slot_1.setMargin(0)
        self.label_slot_1.setIndent(4)

        self.verticalLayout_14.addWidget(self.label_slot_1)

        self.label_slot_1_rom = QLabel(self.Slot_1_2)
        self.label_slot_1_rom.setObjectName(u"label_slot_1_rom")
        self.label_slot_1_rom.setIndent(4)

        self.verticalLayout_14.addWidget(self.label_slot_1_rom)

        self.label_slot_1_fw = QLabel(self.Slot_1_2)
        self.label_slot_1_fw.setObjectName(u"label_slot_1_fw")
        self.label_slot_1_fw.setIndent(4)

        self.verticalLayout_14.addWidget(self.label_slot_1_fw)

        self.label_slot_1_info = QLabel(self.Slot_1_2)
        self.label_slot_1_info.setObjectName(u"label_slot_1_info")
        self.label_slot_1_info.setMargin(0)
        self.label_slot_1_info.setIndent(4)

        self.verticalLayout_14.addWidget(self.label_slot_1_info)


        self.horizontalLayout_2.addWidget(self.Slot_1_2)

        self.Slot_2_2 = QFrame(self.InfoGroupBox)
        self.Slot_2_2.setObjectName(u"Slot_2_2")
        self.Slot_2_2.setMinimumSize(QSize(0, 160))
        self.Slot_2_2.setStyleSheet(u".QFrame { border: 2px solid gray; }")
        self.Slot_2_2.setFrameShape(QFrame.Box)
        self.Slot_2_2.setFrameShadow(QFrame.Sunken)
        self.verticalLayout_13 = QVBoxLayout(self.Slot_2_2)
        self.verticalLayout_13.setSpacing(2)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(4, 4, 4, 4)
        self.label_18 = QLabel(self.Slot_2_2)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font)
        self.label_18.setIndent(4)

        self.verticalLayout_13.addWidget(self.label_18)

        self.label_slot_2 = QLabel(self.Slot_2_2)
        self.label_slot_2.setObjectName(u"label_slot_2")
        self.label_slot_2.setMinimumSize(QSize(0, 0))
        self.label_slot_2.setMargin(0)
        self.label_slot_2.setIndent(4)

        self.verticalLayout_13.addWidget(self.label_slot_2)

        self.label_slot_2_rom = QLabel(self.Slot_2_2)
        self.label_slot_2_rom.setObjectName(u"label_slot_2_rom")
        self.label_slot_2_rom.setIndent(4)

        self.verticalLayout_13.addWidget(self.label_slot_2_rom)

        self.label_slot_2_fw = QLabel(self.Slot_2_2)
        self.label_slot_2_fw.setObjectName(u"label_slot_2_fw")
        self.label_slot_2_fw.setIndent(4)

        self.verticalLayout_13.addWidget(self.label_slot_2_fw)

        self.label_slot_2_info = QLabel(self.Slot_2_2)
        self.label_slot_2_info.setObjectName(u"label_slot_2_info")
        self.label_slot_2_info.setMargin(0)
        self.label_slot_2_info.setIndent(4)

        self.verticalLayout_13.addWidget(self.label_slot_2_info)


        self.horizontalLayout_2.addWidget(self.Slot_2_2)

        self.Slot_3_2 = QFrame(self.InfoGroupBox)
        self.Slot_3_2.setObjectName(u"Slot_3_2")
        self.Slot_3_2.setMinimumSize(QSize(0, 160))
        self.Slot_3_2.setStyleSheet(u".QFrame { border: 2px solid gray; }")
        self.Slot_3_2.setFrameShape(QFrame.NoFrame)
        self.Slot_3_2.setFrameShadow(QFrame.Plain)
        self.verticalLayout_10 = QVBoxLayout(self.Slot_3_2)
        self.verticalLayout_10.setSpacing(2)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(4, 4, 4, 4)
        self.label_19 = QLabel(self.Slot_3_2)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setFont(font)
        self.label_19.setIndent(4)

        self.verticalLayout_10.addWidget(self.label_19)

        self.label_slot_3 = QLabel(self.Slot_3_2)
        self.label_slot_3.setObjectName(u"label_slot_3")
        self.label_slot_3.setMinimumSize(QSize(0, 0))
        self.label_slot_3.setMargin(0)
        self.label_slot_3.setIndent(4)

        self.verticalLayout_10.addWidget(self.label_slot_3)

        self.label_slot_3_rom = QLabel(self.Slot_3_2)
        self.label_slot_3_rom.setObjectName(u"label_slot_3_rom")
        self.label_slot_3_rom.setIndent(4)

        self.verticalLayout_10.addWidget(self.label_slot_3_rom)

        self.label_slot_3_fw = QLabel(self.Slot_3_2)
        self.label_slot_3_fw.setObjectName(u"label_slot_3_fw")
        self.label_slot_3_fw.setIndent(4)

        self.verticalLayout_10.addWidget(self.label_slot_3_fw)

        self.label_slot_3_info = QLabel(self.Slot_3_2)
        self.label_slot_3_info.setObjectName(u"label_slot_3_info")
        self.label_slot_3_info.setMargin(0)
        self.label_slot_3_info.setIndent(4)

        self.verticalLayout_10.addWidget(self.label_slot_3_info)


        self.horizontalLayout_2.addWidget(self.Slot_3_2)

        self.Slot_4_2 = QFrame(self.InfoGroupBox)
        self.Slot_4_2.setObjectName(u"Slot_4_2")
        self.Slot_4_2.setMinimumSize(QSize(0, 160))
        self.Slot_4_2.setStyleSheet(u".QFrame { border: 2px solid gray; }")
        self.Slot_4_2.setFrameShape(QFrame.NoFrame)
        self.Slot_4_2.setFrameShadow(QFrame.Plain)
        self.verticalLayout_8 = QVBoxLayout(self.Slot_4_2)
        self.verticalLayout_8.setSpacing(2)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(4, 4, 4, 4)
        self.label_22 = QLabel(self.Slot_4_2)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setFont(font)
        self.label_22.setIndent(4)

        self.verticalLayout_8.addWidget(self.label_22)

        self.label_slot_4 = QLabel(self.Slot_4_2)
        self.label_slot_4.setObjectName(u"label_slot_4")
        self.label_slot_4.setMinimumSize(QSize(0, 0))
        self.label_slot_4.setMargin(0)
        self.label_slot_4.setIndent(4)

        self.verticalLayout_8.addWidget(self.label_slot_4)

        self.label_slot_4_rom = QLabel(self.Slot_4_2)
        self.label_slot_4_rom.setObjectName(u"label_slot_4_rom")
        self.label_slot_4_rom.setIndent(4)

        self.verticalLayout_8.addWidget(self.label_slot_4_rom)

        self.label_slot_4_fw = QLabel(self.Slot_4_2)
        self.label_slot_4_fw.setObjectName(u"label_slot_4_fw")
        self.label_slot_4_fw.setIndent(4)

        self.verticalLayout_8.addWidget(self.label_slot_4_fw)

        self.label_slot_4_info = QLabel(self.Slot_4_2)
        self.label_slot_4_info.setObjectName(u"label_slot_4_info")
        self.label_slot_4_info.setMargin(0)
        self.label_slot_4_info.setIndent(4)

        self.verticalLayout_8.addWidget(self.label_slot_4_info)


        self.horizontalLayout_2.addWidget(self.Slot_4_2)


        self.verticalLayout.addWidget(self.InfoGroupBox)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 1)
        self.verticalLayout.setStretch(2, 1)
        self.main_tab.addTab(self.tab_aprom, "")

        self.verticalLayout_2.addWidget(self.main_tab)

        self.verticalWidget_1 = QWidget(self.scrollAreaWidgetContents)
        self.verticalWidget_1.setObjectName(u"verticalWidget_1")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.verticalWidget_1.sizePolicy().hasHeightForWidth())
        self.verticalWidget_1.setSizePolicy(sizePolicy6)
        self.verticalWidget_1.setMinimumSize(QSize(0, 0))
        self.verticalWidget_1.setMaximumSize(QSize(16777215, 100))
        self.verticalLayout_16 = QVBoxLayout(self.verticalWidget_1)
        self.verticalLayout_16.setSpacing(2)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(2, 2, 2, 2)
        self.text_browser = QTextBrowser(self.verticalWidget_1)
        self.text_browser.setObjectName(u"text_browser")
        self.text_browser.setMinimumSize(QSize(0, 0))

        self.verticalLayout_16.addWidget(self.text_browser)


        self.verticalLayout_2.addWidget(self.verticalWidget_1)

        self.verticalLayout_2.setStretch(1, 5)
        self.verticalLayout_2.setStretch(2, 1)
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_3.addWidget(self.scrollArea)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1250, 18))
        self.menubar.setDefaultUp(False)
        self.menuProject = QMenu(self.menubar)
        self.menuProject.setObjectName(u"menuProject")
        self.menuProject.setGeometry(QRect(103, 109, 110, 93))
        self.menuSetting = QMenu(self.menubar)
        self.menuSetting.setObjectName(u"menuSetting")
        self.menuI2C_Clock_Setting = QMenu(self.menuSetting)
        self.menuI2C_Clock_Setting.setObjectName(u"menuI2C_Clock_Setting")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuProject.menuAction())
        self.menubar.addAction(self.menuSetting.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuProject.addAction(self.actionLoad_Setting)
        self.menuProject.addAction(self.actionSave_Setting)
        self.menuProject.addSeparator()
        self.menuSetting.addSeparator()
        self.menuSetting.addAction(self.actionOffline_Mode_Setting)
        self.menuSetting.addAction(self.actionView_SPD_Detail)
        self.menuSetting.addAction(self.menuI2C_Clock_Setting.menuAction())
        self.menuI2C_Clock_Setting.addAction(self.action100k)
        self.menuI2C_Clock_Setting.addAction(self.action200k)
        self.menuI2C_Clock_Setting.addAction(self.action400k)
        self.menuHelp.addAction(self.actionUser_Manual)
        self.menuHelp.addAction(self.actionVersion)

        self.retranslateUi(MainWindow)

        self.main_tab.setCurrentIndex(0)
        self.btn_connect.setDefault(False)
        self.tabWidget.setCurrentIndex(0)
        self.tabWidget_2.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionLoad_Setting.setText(QCoreApplication.translate("MainWindow", u"Load Setting", None))
        self.actionSave_Setting.setText(QCoreApplication.translate("MainWindow", u"Save Setting", None))
        self.actionOffline_Setting.setText(QCoreApplication.translate("MainWindow", u"Write bin into Data Flash", None))
        self.actionExport_SPD_Information.setText(QCoreApplication.translate("MainWindow", u"Export SPD Information", None))
        self.actionImport_SPD_Information.setText(QCoreApplication.translate("MainWindow", u"Import SPD Information", None))
        self.actionShow_SPD_Information.setText(QCoreApplication.translate("MainWindow", u"SPD Information Setting (Complete)", None))
        self.actionSPD_Information_Setting.setText(QCoreApplication.translate("MainWindow", u"SPD Information Setting (Simple)", None))
        self.actionImport_SPD_file.setText(QCoreApplication.translate("MainWindow", u"Import SPD file", None))
        self.actionExport_SPD_file.setText(QCoreApplication.translate("MainWindow", u"Export SPD file", None))
        self.actionSimple.setText(QCoreApplication.translate("MainWindow", u"Simple", None))
        self.actionUser_Manual.setText(QCoreApplication.translate("MainWindow", u"User Manual", None))
        self.actionVersion.setText(QCoreApplication.translate("MainWindow", u"Version", None))
        self.actionExtend_Modes.setText(QCoreApplication.translate("MainWindow", u"Extend Mode", None))
        self.actionExtend_Mode.setText(QCoreApplication.translate("MainWindow", u"Extend_Mode", None))
        self.actionOffline_Mode_Setting.setText(QCoreApplication.translate("MainWindow", u"Offline Mode Setting", None))
        self.actionView_SPD_Detail.setText(QCoreApplication.translate("MainWindow", u"SPD Detail Setting", None))
        self.action100k.setText(QCoreApplication.translate("MainWindow", u"100k", None))
        self.action200k.setText(QCoreApplication.translate("MainWindow", u"200k", None))
        self.action400k.setText(QCoreApplication.translate("MainWindow", u"400k", None))
        self.label_nuvoton.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.spd_operation.setTitle(QCoreApplication.translate("MainWindow", u"USB connect", None))
        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.label_connect.setText(QCoreApplication.translate("MainWindow", u"USB Status: Disconnected ", None))
        self.horizontalGroupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Import SPD", None))
        self.btn_spd.setText(QCoreApplication.translate("MainWindow", u"Browse", None))
        self.horizontalGroupBox.setTitle(QCoreApplication.translate("MainWindow", u"Export SPD", None))
        self.btn_export.setText(QCoreApplication.translate("MainWindow", u"Browse", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Read SPD ", None))
        self.radioButton_slot_0.setText(QCoreApplication.translate("MainWindow", u"SLOT 0", None))
        self.radioButton_slot_1.setText(QCoreApplication.translate("MainWindow", u"SLOT 1", None))
        self.radioButton_slot_all.setText(QCoreApplication.translate("MainWindow", u"Imported SPD", None))
        self.radioButton_slot_2.setText(QCoreApplication.translate("MainWindow", u"SLOT 2", None))
        self.radioButton_slot_4.setText(QCoreApplication.translate("MainWindow", u"SLOT 4", None))
        self.radioButton_slot_3.setText(QCoreApplication.translate("MainWindow", u"SLOT 3", None))
        self.label_hide.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Memory Type", None))
        self.label_sdram_0.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"DIMM Type", None))
        self.label_sdram_1.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Module Density", None))
        self.label_sdram_2.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Module Ranks", None))
        self.label_sdram_3.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Module Speed", None))
        self.label_sdram_4.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"Module Bus Width", None))
        self.label_sdram_5.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Module Voltage", None))
        self.label_sdram_6.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"SDRAM Density", None))
        self.label_sdram_7.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"SDRAM Width", None))
        self.label_sdram_8.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"SDRAM Banks", None))
        self.label_sdram_9.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Number of Row", None))
        self.label_sdram_10.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"Number of Column", None))
        self.label_sdram_11.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"SDRAM", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"Serial Number", None))
        self.label_manufac_1.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"CRC (0 ~ 509)", None))
        self.label_manufac_0.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"Part Number", None))
        self.label_manufac_2.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"DRAM ID", None))
        self.label_manufac_3.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"Module ID", None))
        self.label_manufac_4.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_48.setText(QCoreApplication.translate("MainWindow", u"Manufacture Location", None))
        self.label_manufac_5.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Manufacture Date", None))
        self.label_manufac_6.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"Manufacturing", None))
        self.label_52.setText(QCoreApplication.translate("MainWindow", u"CL Support", None))
        self.label_clk_0.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_57.setText(QCoreApplication.translate("MainWindow", u"CL-tAA", None))
        self.label_clk_1.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_54.setText(QCoreApplication.translate("MainWindow", u"tRCD", None))
        self.label_clk_2.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_58.setText(QCoreApplication.translate("MainWindow", u"tRP", None))
        self.label_clk_3.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_60.setText(QCoreApplication.translate("MainWindow", u"tRAS", None))
        self.label_clk_4.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), QCoreApplication.translate("MainWindow", u"CLK", None))
        self.label_62.setText(QCoreApplication.translate("MainWindow", u"SPD Module Revision", None))
        self.label_specific_0.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_64.setText(QCoreApplication.translate("MainWindow", u"SPD ID", None))
        self.label_specific_1.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_66.setText(QCoreApplication.translate("MainWindow", u"SPD Revision", None))
        self.label_specific_2.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_72.setText(QCoreApplication.translate("MainWindow", u"SPD Device Type", None))
        self.label_specific_3.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_68.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 ID", None))
        self.label_specific_4.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_70.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Revision", None))
        self.label_specific_5.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_76.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Device Type", None))
        self.label_specific_6.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_78.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 ID", None))
        self.label_specific_7.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_81.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Revision", None))
        self.label_specific_8.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_69.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Device Type", None))
        self.label_specific_9.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_79.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 ID", None))
        self.label_specific_10.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_85.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Revision", None))
        self.label_specific_11.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_86.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Device Type", None))
        self.label_specific_12.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_89.setText(QCoreApplication.translate("MainWindow", u"Tsensor ID", None))
        self.label_specific_13.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_91.setText(QCoreApplication.translate("MainWindow", u"Tsensor Revision", None))
        self.label_specific_14.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_94.setText(QCoreApplication.translate("MainWindow", u"Tsensor Device Type", None))
        self.label_specific_15.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_74.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_6), QCoreApplication.translate("MainWindow", u"Specific", None))
        self.groupBox3.setTitle(QCoreApplication.translate("MainWindow", u"Write SPD", None))
        self.checkBox_slot_1.setText(QCoreApplication.translate("MainWindow", u"SLOT 1", None))
        self.checkBox_slot_2.setText(QCoreApplication.translate("MainWindow", u"SLOT 2", None))
        self.checkBox_slot_0.setText(QCoreApplication.translate("MainWindow", u"SLOT 0", None))
        self.checkBox_slot_3.setText(QCoreApplication.translate("MainWindow", u"SLOT 3", None))
        self.checkBox_slot_4.setText(QCoreApplication.translate("MainWindow", u"SLOT 4", None))
        self.checkBox_slot_all.setText(QCoreApplication.translate("MainWindow", u"ALL SLOT", None))
        self.btn_program_spd.setText(QCoreApplication.translate("MainWindow", u"Program", None))
        self.label_95.setText(QCoreApplication.translate("MainWindow", u"Key Byte / Host Bus Command Protocol Type", None))
        self.comboBox_sdram_0.setItemText(0, QCoreApplication.translate("MainWindow", u"DDR5 SDRAM ", None))
        self.comboBox_sdram_0.setItemText(1, QCoreApplication.translate("MainWindow", u"DDR5 NVDIMM-P", None))

        self.label_96.setText(QCoreApplication.translate("MainWindow", u"Module Type Hybrid", None))
        self.comboBox_sdram_1.setItemText(0, QCoreApplication.translate("MainWindow", u"Not hybrid", None))
        self.comboBox_sdram_1.setItemText(1, QCoreApplication.translate("MainWindow", u"NVDIMM-N Hybrid", None))
        self.comboBox_sdram_1.setItemText(2, QCoreApplication.translate("MainWindow", u"NVDIMM-P Hybrid", None))

        self.label_97.setText(QCoreApplication.translate("MainWindow", u"Base Module Type", None))
        self.comboBox_sdram_2.setItemText(0, QCoreApplication.translate("MainWindow", u"RDIMM", None))
        self.comboBox_sdram_2.setItemText(1, QCoreApplication.translate("MainWindow", u"UDIMM", None))
        self.comboBox_sdram_2.setItemText(2, QCoreApplication.translate("MainWindow", u"SODIMM", None))
        self.comboBox_sdram_2.setItemText(3, QCoreApplication.translate("MainWindow", u"LRDIMM", None))
        self.comboBox_sdram_2.setItemText(4, QCoreApplication.translate("MainWindow", u"CUDIMM", None))
        self.comboBox_sdram_2.setItemText(5, QCoreApplication.translate("MainWindow", u"CSODIMM", None))
        self.comboBox_sdram_2.setItemText(6, QCoreApplication.translate("MainWindow", u"MRDIMM", None))
        self.comboBox_sdram_2.setItemText(7, QCoreApplication.translate("MainWindow", u"CAMM2", None))
        self.comboBox_sdram_2.setItemText(8, QCoreApplication.translate("MainWindow", u"DDIMM", None))
        self.comboBox_sdram_2.setItemText(9, QCoreApplication.translate("MainWindow", u"Solder Down", None))

        self.label_98.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM Die Per Package", None))
        self.comboBox_sdram_3.setItemText(0, QCoreApplication.translate("MainWindow", u"1 die; Monolithic", None))
        self.comboBox_sdram_3.setItemText(1, QCoreApplication.translate("MainWindow", u"2 die; Dual-die package", None))
        self.comboBox_sdram_3.setItemText(2, QCoreApplication.translate("MainWindow", u"2 die; 2H 3DS", None))
        self.comboBox_sdram_3.setItemText(3, QCoreApplication.translate("MainWindow", u"4 die; 4H 3DS", None))
        self.comboBox_sdram_3.setItemText(4, QCoreApplication.translate("MainWindow", u"8 die; 8H 3DS", None))
        self.comboBox_sdram_3.setItemText(5, QCoreApplication.translate("MainWindow", u"16 die; 16H 3DS", None))

        self.label_99.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM Density Per Die", None))
        self.comboBox_sdram_4.setItemText(0, QCoreApplication.translate("MainWindow", u"No Defined", None))
        self.comboBox_sdram_4.setItemText(1, QCoreApplication.translate("MainWindow", u"4 Gb", None))
        self.comboBox_sdram_4.setItemText(2, QCoreApplication.translate("MainWindow", u"8 Gb", None))
        self.comboBox_sdram_4.setItemText(3, QCoreApplication.translate("MainWindow", u"12 Gb", None))
        self.comboBox_sdram_4.setItemText(4, QCoreApplication.translate("MainWindow", u"16 Gb", None))
        self.comboBox_sdram_4.setItemText(5, QCoreApplication.translate("MainWindow", u"24 Gb", None))
        self.comboBox_sdram_4.setItemText(6, QCoreApplication.translate("MainWindow", u"32 Gb", None))
        self.comboBox_sdram_4.setItemText(7, QCoreApplication.translate("MainWindow", u"48 Gb", None))
        self.comboBox_sdram_4.setItemText(8, QCoreApplication.translate("MainWindow", u"64 Gb", None))

        self.label_100.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM Addressing (col x row)", None))
        self.comboBox_sdram_5.setItemText(0, QCoreApplication.translate("MainWindow", u"10 x 16", None))
        self.comboBox_sdram_5.setItemText(1, QCoreApplication.translate("MainWindow", u"10 x 17", None))
        self.comboBox_sdram_5.setItemText(2, QCoreApplication.translate("MainWindow", u"10 x 18", None))
        self.comboBox_sdram_5.setItemText(3, QCoreApplication.translate("MainWindow", u"11 x 16", None))
        self.comboBox_sdram_5.setItemText(4, QCoreApplication.translate("MainWindow", u"11 x 17", None))
        self.comboBox_sdram_5.setItemText(5, QCoreApplication.translate("MainWindow", u"11 x 18", None))

        self.label_101.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM I/O Width", None))
        self.comboBox_sdram_6.setItemText(0, QCoreApplication.translate("MainWindow", u"x4", None))
        self.comboBox_sdram_6.setItemText(1, QCoreApplication.translate("MainWindow", u"x8", None))
        self.comboBox_sdram_6.setItemText(2, QCoreApplication.translate("MainWindow", u"x16", None))
        self.comboBox_sdram_6.setItemText(3, QCoreApplication.translate("MainWindow", u"x32", None))

        self.label_102.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM Bank Groups", None))
        self.comboBox_sdram_7.setItemText(0, QCoreApplication.translate("MainWindow", u"1 bank group", None))
        self.comboBox_sdram_7.setItemText(1, QCoreApplication.translate("MainWindow", u"2 bank groups", None))
        self.comboBox_sdram_7.setItemText(2, QCoreApplication.translate("MainWindow", u"4 bank groups", None))
        self.comboBox_sdram_7.setItemText(3, QCoreApplication.translate("MainWindow", u"8 bank groups", None))

        self.label_103.setText(QCoreApplication.translate("MainWindow", u"1st SDRAM Banks Per Bank Group", None))
        self.comboBox_sdram_8.setItemText(0, QCoreApplication.translate("MainWindow", u"1 bank per group", None))
        self.comboBox_sdram_8.setItemText(1, QCoreApplication.translate("MainWindow", u"2 banks per group", None))
        self.comboBox_sdram_8.setItemText(2, QCoreApplication.translate("MainWindow", u"4 banks per group", None))

        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_7), QCoreApplication.translate("MainWindow", u"SDRAM Config", None))
        self.checkBox_cl_0.setText(QCoreApplication.translate("MainWindow", u"20", None))
        self.checkBox_cl_3.setText(QCoreApplication.translate("MainWindow", u"26", None))
        self.checkBox_cl_1.setText(QCoreApplication.translate("MainWindow", u"22", None))
        self.checkBox_cl_6.setText(QCoreApplication.translate("MainWindow", u"32", None))
        self.checkBox_cl_9.setText(QCoreApplication.translate("MainWindow", u"38", None))
        self.checkBox_cl_8.setText(QCoreApplication.translate("MainWindow", u"36", None))
        self.checkBox_cl_4.setText(QCoreApplication.translate("MainWindow", u"28", None))
        self.checkBox_cl_2.setText(QCoreApplication.translate("MainWindow", u"24", None))
        self.checkBox_cl_5.setText(QCoreApplication.translate("MainWindow", u"30", None))
        self.checkBox_cl_15.setText(QCoreApplication.translate("MainWindow", u"50", None))
        self.checkBox_cl_12.setText(QCoreApplication.translate("MainWindow", u"44", None))
        self.checkBox_cl_7.setText(QCoreApplication.translate("MainWindow", u"34", None))
        self.checkBox_cl_11.setText(QCoreApplication.translate("MainWindow", u"42", None))
        self.checkBox_cl_10.setText(QCoreApplication.translate("MainWindow", u"40", None))
        self.checkBox_cl_16.setText(QCoreApplication.translate("MainWindow", u"52", None))
        self.checkBox_cl_18.setText(QCoreApplication.translate("MainWindow", u"56", None))
        self.checkBox_cl_17.setText(QCoreApplication.translate("MainWindow", u"54", None))
        self.checkBox_cl_13.setText(QCoreApplication.translate("MainWindow", u"46", None))
        self.checkBox_cl_14.setText(QCoreApplication.translate("MainWindow", u"48", None))
        self.checkBox_cl_25.setText(QCoreApplication.translate("MainWindow", u"70", None))
        self.checkBox_cl_21.setText(QCoreApplication.translate("MainWindow", u"62", None))
        self.checkBox_cl_20.setText(QCoreApplication.translate("MainWindow", u"60", None))
        self.checkBox_cl_26.setText(QCoreApplication.translate("MainWindow", u"72", None))
        self.checkBox_cl_19.setText(QCoreApplication.translate("MainWindow", u"58", None))
        self.checkBox_cl_24.setText(QCoreApplication.translate("MainWindow", u"68", None))
        self.checkBox_cl_29.setText(QCoreApplication.translate("MainWindow", u"78", None))
        self.checkBox_cl_22.setText(QCoreApplication.translate("MainWindow", u"64", None))
        self.checkBox_cl_23.setText(QCoreApplication.translate("MainWindow", u"66", None))
        self.checkBox_cl_27.setText(QCoreApplication.translate("MainWindow", u"74", None))
        self.checkBox_cl_28.setText(QCoreApplication.translate("MainWindow", u"76", None))
        self.checkBox_cl_34.setText(QCoreApplication.translate("MainWindow", u"88", None))
        self.checkBox_cl_30.setText(QCoreApplication.translate("MainWindow", u"80", None))
        self.checkBox_cl_32.setText(QCoreApplication.translate("MainWindow", u"84", None))
        self.checkBox_cl_31.setText(QCoreApplication.translate("MainWindow", u"82", None))
        self.checkBox_cl_33.setText(QCoreApplication.translate("MainWindow", u"86", None))
        self.checkBox_cl_39.setText(QCoreApplication.translate("MainWindow", u"98", None))
        self.checkBox_cl_38.setText(QCoreApplication.translate("MainWindow", u"96", None))
        self.checkBox_cl_36.setText(QCoreApplication.translate("MainWindow", u"92", None))
        self.checkBox_cl_37.setText(QCoreApplication.translate("MainWindow", u"94", None))
        self.checkBox_cl_35.setText(QCoreApplication.translate("MainWindow", u"90", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_8), QCoreApplication.translate("MainWindow", u"CL Support", None))
        self.label_104.setText(QCoreApplication.translate("MainWindow", u"SDRAM Read Command to First Data(CAS Latency) (ps)", None))
        self.label_105.setText(QCoreApplication.translate("MainWindow", u"SDRAM Activate to Read or Write Command Delay (ps)", None))
        self.label_106.setText(QCoreApplication.translate("MainWindow", u"SDRAM Row Precharge Time (ps)", None))
        self.label_107.setText(QCoreApplication.translate("MainWindow", u"SDRAM Activate to Precharge Command Period (ps)", None))
        self.label_108.setText(QCoreApplication.translate("MainWindow", u"SDRAM Activate to Activate or Refresh Command Period (ps)", None))
        self.label_111.setText(QCoreApplication.translate("MainWindow", u"SDRAM Write Recovery Time (ps)", None))
        self.label_110.setText(QCoreApplication.translate("MainWindow", u"SDRAM Normal Refresh Recovery Time (ps)", None))
        self.label_112.setText(QCoreApplication.translate("MainWindow", u"SDRAM Fine Granularity Refresh Recovery Time (ps)", None))
        self.label_109.setText(QCoreApplication.translate("MainWindow", u"SDRAM Same Bank Refresh Recovery Time (ps)", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_9), QCoreApplication.translate("MainWindow", u"CLK Config", None))
        self.label_113.setText(QCoreApplication.translate("MainWindow", u"Revision", None))
        self.label_114.setText(QCoreApplication.translate("MainWindow", u"SPD Manufacturer ID Code", None))
        self.checkBox_ms_0.setText(QCoreApplication.translate("MainWindow", u"SPD Installed", None))
        self.label_115.setText(QCoreApplication.translate("MainWindow", u"SPD Device Type", None))
        self.comboBox_ms_0.setItemText(0, QCoreApplication.translate("MainWindow", u"SPD5118", None))
        self.comboBox_ms_0.setItemText(1, QCoreApplication.translate("MainWindow", u"ESPD5216", None))

        self.label_116.setText(QCoreApplication.translate("MainWindow", u"SPD Revision", None))
        self.label_117.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Manufacturer ID Code", None))
        self.checkBox_ms_1.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Installed", None))
        self.label_118.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Device Type", None))
        self.comboBox_ms_1.setItemText(0, QCoreApplication.translate("MainWindow", u"PMIC5000", None))
        self.comboBox_ms_1.setItemText(1, QCoreApplication.translate("MainWindow", u"PMIC5010", None))
        self.comboBox_ms_1.setItemText(2, QCoreApplication.translate("MainWindow", u"PMIC5100", None))
        self.comboBox_ms_1.setItemText(3, QCoreApplication.translate("MainWindow", u"PMIC5020", None))
        self.comboBox_ms_1.setItemText(4, QCoreApplication.translate("MainWindow", u"PMIC5120", None))
        self.comboBox_ms_1.setItemText(5, QCoreApplication.translate("MainWindow", u"PMIC5200", None))
        self.comboBox_ms_1.setItemText(6, QCoreApplication.translate("MainWindow", u"PMIC5030", None))

        self.label_119.setText(QCoreApplication.translate("MainWindow", u"PMIC 0 Revision", None))
        self.label_120.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Manufacturer ID Code", None))
        self.checkBox_ms_2.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Installed", None))
        self.label_121.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Device Type", None))
        self.comboBox_ms_2.setItemText(0, QCoreApplication.translate("MainWindow", u"PMIC5000", None))
        self.comboBox_ms_2.setItemText(1, QCoreApplication.translate("MainWindow", u"PMIC5010", None))
        self.comboBox_ms_2.setItemText(2, QCoreApplication.translate("MainWindow", u"PMIC5100", None))
        self.comboBox_ms_2.setItemText(3, QCoreApplication.translate("MainWindow", u"PMIC5020", None))
        self.comboBox_ms_2.setItemText(4, QCoreApplication.translate("MainWindow", u"PMIC5120", None))
        self.comboBox_ms_2.setItemText(5, QCoreApplication.translate("MainWindow", u"PMIC5200", None))
        self.comboBox_ms_2.setItemText(6, QCoreApplication.translate("MainWindow", u"PMIC5030", None))

        self.label_122.setText(QCoreApplication.translate("MainWindow", u"PMIC 1 Revision", None))
        self.label_123.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Manufacturer ID Code", None))
        self.checkBox_ms_3.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Installed", None))
        self.label_124.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Device Type", None))
        self.comboBox_ms_3.setItemText(0, QCoreApplication.translate("MainWindow", u"PMIC5000", None))
        self.comboBox_ms_3.setItemText(1, QCoreApplication.translate("MainWindow", u"PMIC5010", None))
        self.comboBox_ms_3.setItemText(2, QCoreApplication.translate("MainWindow", u"PMIC5100", None))
        self.comboBox_ms_3.setItemText(3, QCoreApplication.translate("MainWindow", u"PMIC5020", None))
        self.comboBox_ms_3.setItemText(4, QCoreApplication.translate("MainWindow", u"PMIC5120", None))
        self.comboBox_ms_3.setItemText(5, QCoreApplication.translate("MainWindow", u"PMIC5200", None))
        self.comboBox_ms_3.setItemText(6, QCoreApplication.translate("MainWindow", u"PMIC5030", None))

        self.label_125.setText(QCoreApplication.translate("MainWindow", u"PMIC 2 Revision", None))
        self.label_126.setText(QCoreApplication.translate("MainWindow", u"Thermal Sensors Manufacturer ID Code", None))
        self.checkBox_ms_4.setText(QCoreApplication.translate("MainWindow", u"Thermal Sensors 0 Installed", None))
        self.checkBox_ms_5.setText(QCoreApplication.translate("MainWindow", u"Thermal Sensors 1 Installed", None))
        self.label_127.setText(QCoreApplication.translate("MainWindow", u"Thermal Sensors Device Type", None))
        self.comboBox_ms_4.setItemText(0, QCoreApplication.translate("MainWindow", u"TS5111", None))
        self.comboBox_ms_4.setItemText(1, QCoreApplication.translate("MainWindow", u"TS5110", None))
        self.comboBox_ms_4.setItemText(2, QCoreApplication.translate("MainWindow", u"TS5211", None))
        self.comboBox_ms_4.setItemText(3, QCoreApplication.translate("MainWindow", u"TS5210", None))

        self.label_128.setText(QCoreApplication.translate("MainWindow", u"Thermal Sensors Revision", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_10), QCoreApplication.translate("MainWindow", u"Module Specific", None))
        self.label_129.setText(QCoreApplication.translate("MainWindow", u"Module Organization Rank Mix", None))
        self.comboBox_mi_0.setItemText(0, QCoreApplication.translate("MainWindow", u"Symmetrical", None))
        self.comboBox_mi_0.setItemText(1, QCoreApplication.translate("MainWindow", u"Asymmetrical", None))

        self.label_130.setText(QCoreApplication.translate("MainWindow", u"Number of Package Ranks per Sub-Channel", None))
        self.label_131.setText(QCoreApplication.translate("MainWindow", u"Number of Sub-Channels per DIMM", None))
        self.comboBox_mi_1.setItemText(0, QCoreApplication.translate("MainWindow", u"1 sub-channel", None))
        self.comboBox_mi_1.setItemText(1, QCoreApplication.translate("MainWindow", u"2 sub-channels", None))
        self.comboBox_mi_1.setItemText(2, QCoreApplication.translate("MainWindow", u"4 sub-channels", None))
        self.comboBox_mi_1.setItemText(3, QCoreApplication.translate("MainWindow", u"8 sub-channels", None))

        self.label_132.setText(QCoreApplication.translate("MainWindow", u"Bus width extension per Sub-Channel", None))
        self.comboBox_mi_2.setItemText(0, QCoreApplication.translate("MainWindow", u"No Extension", None))
        self.comboBox_mi_2.setItemText(1, QCoreApplication.translate("MainWindow", u"4 bits", None))
        self.comboBox_mi_2.setItemText(2, QCoreApplication.translate("MainWindow", u"8 bits", None))

        self.label_133.setText(QCoreApplication.translate("MainWindow", u"Primary bus width per Sub-Channel", None))
        self.comboBox_mi_3.setItemText(0, QCoreApplication.translate("MainWindow", u"8 bits", None))
        self.comboBox_mi_3.setItemText(1, QCoreApplication.translate("MainWindow", u"16 bits", None))
        self.comboBox_mi_3.setItemText(2, QCoreApplication.translate("MainWindow", u"32 bits", None))
        self.comboBox_mi_3.setItemText(3, QCoreApplication.translate("MainWindow", u"64 bits", None))

        self.label_134.setText(QCoreApplication.translate("MainWindow", u"Module Manufacturer ID Code", None))
        self.label_135.setText(QCoreApplication.translate("MainWindow", u"Location", None))
        self.label_136.setText(QCoreApplication.translate("MainWindow", u"Module Manufacturing Date", None))
        self.label_137.setText(QCoreApplication.translate("MainWindow", u"Module Serial Number", None))
        self.label_138.setText(QCoreApplication.translate("MainWindow", u"Module Part Number", None))
        self.label_139.setText(QCoreApplication.translate("MainWindow", u"Module Revision Code", None))
        self.label_140.setText(QCoreApplication.translate("MainWindow", u"DRAM Manufacturer ID Code", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_11), QCoreApplication.translate("MainWindow", u"Manufacturing Info", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.tab_spd), QCoreApplication.translate("MainWindow", u"SPD Information", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"File Information", None))
        self.label_144.setText(QCoreApplication.translate("MainWindow", u"APROM File:", None))
        self.btn_ap.setText(QCoreApplication.translate("MainWindow", u"Browse", None))
        self.label_file_size.setText(QCoreApplication.translate("MainWindow", u"APROM File Size: 00000000 Bytes", None))
        self.label_file_checksum.setText(QCoreApplication.translate("MainWindow", u"APROM File Checksum: 0xFFFF", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("MainWindow", u"Program", None))
        self.label_145.setText(QCoreApplication.translate("MainWindow", u"Program:", None))
        self.checkBox2_slot_0.setText(QCoreApplication.translate("MainWindow", u"SLOT 0", None))
        self.checkBox2_slot_1.setText(QCoreApplication.translate("MainWindow", u"SLOT 1", None))
        self.checkBox2_slot_2.setText(QCoreApplication.translate("MainWindow", u"SLOT 2", None))
        self.checkBox2_slot_3.setText(QCoreApplication.translate("MainWindow", u"SLOT 3", None))
        self.checkBox2_slot_4.setText(QCoreApplication.translate("MainWindow", u"SLOT 4", None))
        self.checkBox2_slot_all.setText(QCoreApplication.translate("MainWindow", u"All SLOT", None))
        self.btn_program_ap.setText(QCoreApplication.translate("MainWindow", u"Program", None))
        self.label_progress_state.setText(QCoreApplication.translate("MainWindow", u"Progress: Writing", None))
        self.InfoGroupBox.setTitle(QCoreApplication.translate("MainWindow", u" Slot Information", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"SLOT 0", None))
        self.label_slot_0.setText(QCoreApplication.translate("MainWindow", u"Not Connected", None))
        self.label_slot_0_rom.setText(QCoreApplication.translate("MainWindow", u"Boot Status: None", None))
        self.label_slot_0_fw.setText(QCoreApplication.translate("MainWindow", u"FW Version: NAN", None))
        self.label_slot_0_info.setText(QCoreApplication.translate("MainWindow", u"Customer ID: NAN", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"SLOT 1", None))
        self.label_slot_1.setText(QCoreApplication.translate("MainWindow", u"Not Connected", None))
        self.label_slot_1_rom.setText(QCoreApplication.translate("MainWindow", u"Boot Status: None", None))
        self.label_slot_1_fw.setText(QCoreApplication.translate("MainWindow", u"FW Version: NAN", None))
        self.label_slot_1_info.setText(QCoreApplication.translate("MainWindow", u"Customer ID: NAN", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"SLOT 2", None))
        self.label_slot_2.setText(QCoreApplication.translate("MainWindow", u"Not Connected", None))
        self.label_slot_2_rom.setText(QCoreApplication.translate("MainWindow", u"Boot Status: None", None))
        self.label_slot_2_fw.setText(QCoreApplication.translate("MainWindow", u"FW Version: NAN", None))
        self.label_slot_2_info.setText(QCoreApplication.translate("MainWindow", u"Customer ID: NAN", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"SLOT 3", None))
        self.label_slot_3.setText(QCoreApplication.translate("MainWindow", u"Not Connected", None))
        self.label_slot_3_rom.setText(QCoreApplication.translate("MainWindow", u"Boot Status: None", None))
        self.label_slot_3_fw.setText(QCoreApplication.translate("MainWindow", u"FW Version: NAN", None))
        self.label_slot_3_info.setText(QCoreApplication.translate("MainWindow", u"Customer ID: NAN", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"SLOT 4", None))
        self.label_slot_4.setText(QCoreApplication.translate("MainWindow", u"Not Connected", None))
        self.label_slot_4_rom.setText(QCoreApplication.translate("MainWindow", u"Boot Status: None", None))
        self.label_slot_4_fw.setText(QCoreApplication.translate("MainWindow", u"FW Version: NAN", None))
        self.label_slot_4_info.setText(QCoreApplication.translate("MainWindow", u"Customer ID: NAN", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.tab_aprom), QCoreApplication.translate("MainWindow", u"APROM Information", None))
        self.menuProject.setTitle(QCoreApplication.translate("MainWindow", u"Project", None))
        self.menuSetting.setTitle(QCoreApplication.translate("MainWindow", u"Setting", None))
        self.menuI2C_Clock_Setting.setTitle(QCoreApplication.translate("MainWindow", u"I2C Clock Setting", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

