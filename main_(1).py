from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *
from PIL import Image, ImageFilter
from PyQt5.QtGui import QPixmap
import os

app = QApplication([])
ventana = QWidget()
ventana.show()
ventana.setWindowTitle('Memory Card')
ventana.resize(700, 500)
workdir = ''

# Inicio de Widgets

cuadrado = QListWidget()
boton_carpeta = QPushButton('Carpeta')
boton_left = QPushButton('Izquierda')
boton_right = QPushButton('Derecha')
imagen = QLabel('Imagen')
boton_reflejo = QPushButton('Reflejo')
boton_nitidez = QPushButton('Nitidez')
boton_BN = QPushButton('B/N')

# Final de Widgets



# Inicio de layouts

layout_principal = QHBoxLayout()
layout_columna_1 = QVBoxLayout()
layout_columna_2 = QVBoxLayout()
layout_botones = QHBoxLayout()

# ---------------------------------------- #

layout_botones.addWidget(boton_left)
layout_botones.addWidget(boton_right)
layout_botones.addWidget(boton_reflejo)
layout_botones.addWidget(boton_nitidez)
layout_botones.addWidget(boton_BN)

layout_columna_2.addWidget(imagen)
layout_columna_2.addLayout(layout_botones)

layout_columna_1.addWidget(boton_carpeta)
layout_columna_1.addWidget(cuadrado)

layout_principal.addLayout(layout_columna_1)
layout_principal.addLayout(layout_columna_2)

ventana.setLayout(layout_principal)

# Final de layouts

extensiones = ['.jpg', '.jpeg', '.png', 'gif', 'bmp']


# boton_carpeta

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

def chooseWorkDir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()
    filenames = filter(os.listdir(workdir), extensiones)
    for i in filenames:
        cuadrado.addItem(i)
boton_carpeta.clicked.connect(chooseWorkDir)

# inicio imagen
class ImageProcessor():
    def __init__(self):
      self.image = None
      self.dir = None
      self.filename = None
      self.save_dir = 'Modificados/'
       
    def loadImage(self, dir, filename):
        self.dir = dir
        self.filename = filename
        image_path=os.path.join(dir, filename)
        self.image = Image.open(image_path)
   
    def showImage(self, path):
        imagen.hide()
        pixmapimage = QPixmap(path)
        w, h = imagen.width(), imagen.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        imagen.setPixmap(pixmapimage)
        imagen.show()

    def b_n(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_sharp(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
   
    def right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
   
    def left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

def showChosenImage():
    if cuadrado.currentRow() >= 0:
        filename = cuadrado.currentItem().text()
        workimage.loadImage(workdir, filename)
        image_path = os.path.join(workdir, workimage.filename)
        workimage. showImage(image_path)
   


workimage = ImageProcessor()




cuadrado.itemClicked.connect(showChosenImage)    

boton_BN.clicked.connect(workimage.b_n)  
boton_left.clicked.connect(workimage.left)  
boton_nitidez.clicked.connect(workimage.do_sharp)  
boton_reflejo.clicked.connect(workimage.do_mirror)  
boton_right.clicked.connect(workimage.right)  


ventana.show()
app.exec_()
