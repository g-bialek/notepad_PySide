import sys

from PySide6 import QtCore
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QMainWindow, QApplication, QFileDialog, QColorDialog, QFontDialog
from tkinter import *
from tkinter import filedialog

from MainWindow import Ui_Form

class MainWindow(QMainWindow, Ui_Form):
    def __init__(self, *args, obj=None, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.show()

        self.saveFile.pressed.connect(lambda: self.saveFileFn(self.textField.toPlainText()))
        self.newFile.pressed.connect(self.newFileFn)
        self.openFile.pressed.connect(self.openFileFn)
        self.boldBtn.pressed.connect(self.bold)
        self.italicBtn.pressed.connect(self.italic)
        self.underlineBtn.pressed.connect(self.underline)
        self.changeColor.pressed.connect(self.font_color_dialog)
        self.changeFont.pressed.connect(self.font_family_dialog)
        self.toRight.pressed.connect(lambda: self.textField.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight))
        self.toLeft.pressed.connect(lambda: self.textField.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft))
        self.toCenter.pressed.connect(lambda: self.textField.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter))
        self.toJustowanie.pressed.connect(lambda: self.textField.setAlignment(QtCore.Qt.AlignmentFlag.AlignJustify))




    def saveFileFn(self, text):
        textContent = text
        print(textContent)
        filename, _ = QFileDialog.getSaveFileName(self, "Zapisz plik", "", "Pliki tekstowe (*.txt)")
        if filename:
            with open(filename, "w") as f:
                f.write(textContent)

    def newFileFn(self):
        print("NEW FILE")
        self.textField.setText('')

    def openFileFn(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Wczytaj plik", "", "Pliki tekstowe (*.txt)")
        if filename:
            with open(filename, "r") as f:
                self.textField.setPlainText(f.read())

    def bold(self):
        if not self.textField.fontWeight() == QFont.Bold:
            self.textField.setFontWeight(QFont.Bold)
        else:
            self.textField.setFontWeight(QFont.Normal)

    def italic(self):
        if not self.textField.fontItalic():
            self.textField.setFontItalic(True)
        else:
            self.textField.setFontItalic(False)

    def underline(self):
        if not self.textField.fontUnderline():
            self.textField.setFontUnderline(True)
        else:
            self.textField.setFontUnderline(False)

    def font_color_dialog(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.textField.setTextColor(color)

    def font_family_dialog(self):
        ok, font = QFontDialog.getFont()
        print(font, ok)
        if ok:
            self.textField.setCurrentFont(font)

app = QApplication(sys.argv)
w = MainWindow()
app.exec()
