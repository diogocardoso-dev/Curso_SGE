from PyQt5 import QtOpenGL
from PyQt5.QtWidgets import *
from OpenGL.GL import *

class GLCanvas(QtOpenGL.QGLWidget):
    def __init__(self):
        super(GLCanvas, self).__init__()
        self.width = 0              #width of canvas (horizontal raster size)         
        self.height = 0             # height of canvas (vertical raster size)         
        self.left = 0.0             # left limit of clipping window (world)         
        self.right = 0.0            # right limit of clipping window (world)         
        self.bottom = 0.0           # bottom limit of clipping window (world)
        self.top = 0.0              # top limit of clipping window (world)             
    
    def initializeGL(self):         
        glClearColor(1.0, 1.0, 1.0, 1.0) # white color         
        glClear(GL_COLOR_BUFFER_BIT)      
    
    def resizeGL(self, _width, _height):         
        # store GL canvas sizes in object properties         
        self.width = _width         
        self.height = _height         
        # setup the viewport to canvas dimensions         
        glViewport(0, 0, self.width, self.height)         
        # reset the coordinate system         
        glMatrixMode(GL_PROJECTION)         
        glLoadIdentity()         
        # establish the clipping window in world model coordinates         
        # by setting up an orthographic projection         
        self.left = 0.0         
        self.right = float(self.width-1)         
        self.bottom = 0.0         
        self.top = float(self.height-1)         
        glOrtho(self.left, self.right, self.bottom, self.top, -1.0, 1.0)         
        # setup display in model coordinates         
        glMatrixMode(GL_MODELVIEW)         
        glLoadIdentity()      
    
    def paintGL(self):         
        # clear the buffer with the current clear color         
        glClear(GL_COLOR_BUFFER_BIT)         
        # get clipping window sizes in world model coordenates         
        wWorld = self.right-self.left # width of clipping window (world)         
        hWorld = self.top-self.bottom # height of clipping window (world)         
        # draw a triangle, centered at the clipping window, with RGB color at the 3 vertices interpolating smoothly the color in the interior         
        glShadeModel(GL_SMOOTH)         
        xA = self.left   + wWorld / 3.0         
        yA = self.bottom + hWorld / 3.0         
        xB = self.left   + wWorld * (2.0 / 3.0)         
        yB = self.bottom + hWorld / 3.0         
        xC = self.left   + wWorld / 2.0         
        yC = self.bottom + hWorld * (2.0 / 3.0)         
        glBegin(GL_TRIANGLES)         
        glColor3f(1.0, 0.0, 0.0) # red         
        glVertex2f(xA, yA)         
        glColor3f(0.0, 1.0, 0.0) # green         
        glVertex2f(xB, yB)         
        glColor3f(0.0, 0.0, 1.0) # blue         
        glVertex2f(xC, yC)         
        glEnd() 