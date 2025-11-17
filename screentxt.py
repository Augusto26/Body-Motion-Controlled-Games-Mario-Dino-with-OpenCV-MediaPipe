import cv2

class Line_Maker():  # Cria as linhas na tela
    def __init__(self, img, initial_x, initial_y, final_x, final_y, color, thinckness=2):
        self.img = img
        self.initial_y = initial_y
        self.initial_x = initial_x
        self.final_x = final_x
        self.final_y = final_y
        self.color = color
        self.thinckness = thinckness

        cv2.line(
            self.img,(self.initial_x, self.initial_y),(self.final_x, self.final_y),self.color,self.thinckness)  # (img,(initial_x,initial_y),(final_x,final_y),cor,grossura)

class Coordinates():  # Cria as coordenadas X na tela
    def __init__(self,img,height,width,font=cv2.FONT_HERSHEY_DUPLEX,size=0.5,color=(0,0,0),thinckness=1,lineType=cv2.LINE_AA,jump=50 ):
        self.img = img
        self.height = height
        self.font = font
        self.size = size
        self.color = color
        self.thinckness = thinckness
        self.lineType = lineType
        self.width = width
        self.jump = jump
        
        # A funcao for vai percorrer a altura da tela de 50 em 50(valor do pulo) e colocar as escrever as coordenadas x na tela
        for y in range(self.jump, self.width + 1, self.jump):
            cv2.putText(self.img,str(y),(5, y),self.font,self.size,self.color,self.thinckness,self.lineType)

        for x in range(self.jump, self.height + 1, self.jump):
            cv2.putText(self.img,str(x),(x, 15),self.font,self.size,self.color,self.thinckness,self.lineType)


class Text():  # Classe para criar os textos na tela
    def __init__(self,img,text,position,font=cv2.FONT_HERSHEY_DUPLEX,size=0.5,color=(0,0,0),thinckness=1,lineType=cv2.LINE_AA):
        self.img = img
        self.text = text
        self.position = position
        self.font = font
        self.size = size
        self.color = color
        self.thinckness = thinckness
        self.lineType = lineType

        cv2.putText(self.img,self.text,self.position,self.font,self.size,self.color,self.thinckness,self.lineType)


