from PyQt5.QtWidgets import *
import json
class Mywindow(QWidget):
    def __init__(self):
        super().__init__()
        self.asosiy = QVBoxLayout()
        self.f_n_lay = QHBoxLayout()
        self.r_lay = QHBoxLayout()
        self.yil_lay = QHBoxLayout()
        self.janr_lay = QHBoxLayout()
        self.qoshmoq = QPushButton("Qo'shish")
        self.qoshmoq.clicked.connect(self.qosh)
        self.f_name = QLabel("Film nomi:")
        self.f_rej = QLabel("Rejissor:")
        self.f_yil = QLabel("Yili:")
        self.f_janr = QLabel("Janr:")
        self.edt_n = QLineEdit()
        self.edt_r = QLineEdit()
        self.edt_y = QLineEdit()
        self.edt_j = QLineEdit()
        self.f_n_lay.addWidget(self.f_name)
        self.f_n_lay.addWidget(self.edt_n)
        self.r_lay.addWidget(self.f_rej)
        self.r_lay.addWidget(self.edt_r)
        self.yil_lay.addWidget(self.f_yil)
        self.yil_lay.addWidget(self.edt_y)
        self.janr_lay.addWidget(self.f_janr)
        self.janr_lay.addWidget(self.edt_j)
        self.asosiy.addLayout(self.f_n_lay)
        self.asosiy.addLayout(self.r_lay)
        self.asosiy.addLayout(self.yil_lay)
        self.asosiy.addLayout(self.janr_lay)
        self.asosiy.addWidget(self.qoshmoq)
        self.setLayout(self.asosiy)



    def qosh(self):
        nom = self.edt_n.text()
        rej = self.edt_r.text()
        yil = self.edt_y.text()
        janr = self.edt_j.text()
        
        if nom and rej and yil and janr:
            if yil.isdigit():
                self.edt_n.clear()
                self.edt_r.clear()
                self.edt_y.clear()
                self.edt_j.clear()

                dct = {}
                dct["title"] = nom
                dct["director"] = rej
                dct["year"] = yil
                dct["genre"] = janr
                try:
                    f = open("movies.json")
                    mov = json.load(f)
                    f.close()
                except:
                    mov = []

                f = open("movies.json", "w")
                mov.append(dct)
                json.dump(mov, f, indent = 4)  
                QMessageBox().information(self, "Bildirish", "Film muvaffaqiyatli qoshildi")     
            else:
                QMessageBox().warning(self, "Bildirish", "Yilini raqamda kiriting")
        else:
            QMessageBox().warning(self, "Bildirish", "Iltimos barcha maydonlarni toldiring")
app = QApplication([])
win = Mywindow()
win.show()
app.exec_()
