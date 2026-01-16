
# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'guidesignoEbEhN.ui'
##
## Created by: Qt User Interface Compiler version 6.4.3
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QPushButton,
    QSizePolicy, QTextEdit, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(700, 450)
        self.horizontalLayoutWidget = QWidget(Form)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(0, 0, 701, 115))
        self.menuLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.menuLayout.setObjectName(u"menuLayout")
        self.menuLayout.setContentsMargins(0, 0, 0, 0)
        self.fontMenu = QVBoxLayout()
        self.fontMenu.setObjectName(u"fontMenu")
        self.changeColor = QPushButton(self.horizontalLayoutWidget)
        self.changeColor.setObjectName(u"changeColor")

        self.fontMenu.addWidget(self.changeColor)

        self.changeFont = QPushButton(self.horizontalLayoutWidget)
        self.changeFont.setObjectName(u"changeFont")

        self.fontMenu.addWidget(self.changeFont)


        self.menuLayout.addLayout(self.fontMenu)

        self.formatingMenu = QVBoxLayout()
        self.formatingMenu.setObjectName(u"formatingMenu")
        self.boldBtn = QPushButton(self.horizontalLayoutWidget)
        self.boldBtn.setObjectName(u"boldBtn")

        self.formatingMenu.addWidget(self.boldBtn)

        self.italicBtn = QPushButton(self.horizontalLayoutWidget)
        self.italicBtn.setObjectName(u"italicBtn")

        self.formatingMenu.addWidget(self.italicBtn)

        self.underlineBtn = QPushButton(self.horizontalLayoutWidget)
        self.underlineBtn.setObjectName(u"underlineBtn")

        self.formatingMenu.addWidget(self.underlineBtn)


        self.menuLayout.addLayout(self.formatingMenu)

        self.fileMenu = QVBoxLayout()
        self.fileMenu.setObjectName(u"fileMenu")
        self.newFile = QPushButton(self.horizontalLayoutWidget)
        self.newFile.setObjectName(u"newFile")

        self.fileMenu.addWidget(self.newFile)

        self.saveFile = QPushButton(self.horizontalLayoutWidget)
        self.saveFile.setObjectName(u"saveFile")

        self.fileMenu.addWidget(self.saveFile)

        self.openFile = QPushButton(self.horizontalLayoutWidget)
        self.openFile.setObjectName(u"openFile")

        self.fileMenu.addWidget(self.openFile)


        self.menuLayout.addLayout(self.fileMenu)

        self.viewMenu = QGridLayout()
        self.viewMenu.setObjectName(u"viewMenu")
        self.toLeft = QPushButton(self.horizontalLayoutWidget)
        self.toLeft.setObjectName(u"toLeft")

        self.viewMenu.addWidget(self.toLeft, 0, 0, 1, 1)

        self.toRight = QPushButton(self.horizontalLayoutWidget)
        self.toRight.setObjectName(u"toRight")

        self.viewMenu.addWidget(self.toRight, 1, 0, 1, 1)

        self.toJustowanie = QPushButton(self.horizontalLayoutWidget)
        self.toJustowanie.setObjectName(u"toJustowanie")

        self.viewMenu.addWidget(self.toJustowanie, 1, 1, 1, 1)

        self.toCenter = QPushButton(self.horizontalLayoutWidget)
        self.toCenter.setObjectName(u"toCenter")

        self.viewMenu.addWidget(self.toCenter, 0, 1, 1, 1)


        self.menuLayout.addLayout(self.viewMenu)

        self.textField = QTextEdit(Form)
        self.textField.setObjectName(u"textField")
        self.textField.setGeometry(QRect(0, 110, 701, 341))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.changeColor.setText(QCoreApplication.translate("Form", u"font color", None))
        self.changeFont.setText(QCoreApplication.translate("Form", u"font", None))
        self.boldBtn.setText(QCoreApplication.translate("Form", u"bold", None))
        self.italicBtn.setText(QCoreApplication.translate("Form", u"italic", None))
        self.underlineBtn.setText(QCoreApplication.translate("Form", u"underline", None))
        self.newFile.setText(QCoreApplication.translate("Form", u"new file", None))
        self.saveFile.setText(QCoreApplication.translate("Form", u"save file", None))
        self.openFile.setText(QCoreApplication.translate("Form", u"open file", None))
        self.toLeft.setText(QCoreApplication.translate("Form", u"left", None))
        self.toRight.setText(QCoreApplication.translate("Form", u"right", None))
        self.toJustowanie.setText(QCoreApplication.translate("Form", u"justow", None))
        self.toCenter.setText(QCoreApplication.translate("Form", u"center", None))
    # retranslateUi

