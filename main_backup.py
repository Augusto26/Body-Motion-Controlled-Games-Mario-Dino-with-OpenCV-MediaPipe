import cv2
import mediapipe as mp
import customtkinter
from tkinter import PhotoImage
from pynput.keyboard import Controller, Key
import math
import screentxt

def distance(val1,val2): # funcao que calcula a distancia entre dois pontos na tela
    dist = math.hypot(val1-val2)
    return(int(dist))
def Mario_mode():
    global valMario
    valMario = True
    close_window()
def Dino_mode():
    global valDino
    valDino = True
    close_window()
def Game_mode():
    global valMario,valDino
    valMario = False
    valDino = False

    global window
    window = customtkinter.CTk()
    window.geometry("320x200")

    # Carregar a imagem
    mario = PhotoImage(file="images\mario.png")
    dino = PhotoImage(file="images\dino2.png")

    new_width = 100
    new_height = 80

    # Redimensionar a imagem usando subsample   
    mario = mario.subsample(int(mario.width() / new_width), int(mario.height() / new_height))
    dino = dino.subsample(int(dino.width() / new_width), int(dino.height() / new_height))

    # Criar o botão personalizado com a imagem
    #botao mario
    botao = customtkinter.CTkButton(window, image=mario, command=Mario_mode,text="",fg_color="white")
    botao.pack(side="left",padx=10, pady=10)
    #botao dino
    botao2 = customtkinter.CTkButton(window, image=dino, command=Dino_mode,text="",fg_color="white")
    botao2.pack(side="left",padx=10, pady=10,)


    window.mainloop()

def close_window():
    window.destroy()

#Movimentacao universal

def go_up(Ry_hip,Ly_hip,down_line):
    if Ry_hip < down_line or Ly_hip < down_line:
        keyboard.press(Key.up)
    else:
        keyboard.release(Key.up)
def go_down(Ry_shoulder,Ly_shoulder,up_line):
    if Ry_shoulder > up_line or Ly_shoulder > up_line:
        keyboard.press(Key.down)
    else:
        keyboard.release(Key.down)
def go_right(Rx_shoulder,Rx_hand,val_walk):
    if distance(Rx_hand,Rx_shoulder) > val_walk:
        keyboard.press(Key.left)
    else:
        keyboard.release(Key.left)     
def go_left(Lx_shoulder,Lx_hand,val_walk):
    if distance(Lx_shoulder,Lx_hand) > val_walk:
        keyboard.press(Key.right)
    else:
        keyboard.release(Key.right)

#Movimentacao do Mario
def Mario_up(Ry_hip,Ly_hip,down_line):
    if Ry_hip < down_line or Ly_hip < down_line:
        keyboard.press('z')
    else:
        keyboard.release('z')    
def Mario_run(Rx_shoulder,Rx_hand,Lx_shoulder,Lx_hand,val_walk,val_run):
    if distance(Rx_hand,Rx_shoulder) > val_walk and distance(Lx_shoulder,Lx_hand) > val_run and distance(Lx_shoulder,Lx_hand) < val_walk:
        keyboard.press(Key.left)
        keyboard.press('a')
    elif distance(Lx_shoulder,Lx_hand) > val_walk and distance(Rx_hand,Rx_shoulder) > val_run and distance(Rx_hand,Rx_shoulder) < val_walk:
        keyboard.press(Key.right)
        keyboard.press('a')
    else:
        keyboard.release(Key.right)
        keyboard.release('a')
        keyboard.release(Key.left)
def look_up(Ly_mouth,Ry_mouth,Ly_hand,Ry_hand):
    if Ly_hand and Ry_hand < Ly_mouth and Ry_mouth:
        keyboard.press(Key.up)
    else:
        keyboard.release(Key.up)
def correr2(Ly_hip,Ry_hip,Ly_knee,Ry_knee,val_knee,val_walk):
    if distance(Ly_hip,Ly_knee) < val_knee or distance(Ry_hip,Ry_knee) < val_knee and distance(Rx_hand,Rx_shoulder) > val_walk:
        keyboard.press(Key.left)
        keyboard.press('a')
    elif distance(Ly_hip,Ly_knee) < val_knee or distance(Ry_hip,Ry_knee) < val_knee and distance(Lx_shoulder,Lx_hand) > val_walk:
        keyboard.press(Key.right)
        keyboard.press('a')
    else:
        keyboard.release(Key.right)
        keyboard.release('a')
        keyboard.release(Key.left)
def nothing():
    pass

video = cv2.VideoCapture(0)

pose = mp.solutions.pose
PoseD = pose.Pose(min_tracking_confidence=0.5,min_detection_confidence=0.5) #variável de detecçao
mp_draw = mp.solutions.drawing_utils #desenhar as linhas e os pontos dentro dos vídeos

valMario = False
valDino = False

up_line = 280
down_line = 480
val_walk = 150
val_run = 75
val_knee = 40

cv2.namedWindow("Resultado")
#cv2.resizeWindow('Resultado',900, 150)

cv2.createTrackbar("L_cima","Resultado",up_line,600,nothing)
cv2.createTrackbar("L_baixo","Resultado",down_line,600,nothing)
cv2.createTrackbar("Andar","Resultado",val_walk,800,nothing)
cv2.createTrackbar("Correr","Resultado",val_run,800,nothing)

Start = False

keyboard = Controller()

yellow = (0,200,220)
blue = (200,50,0)
red = (0,0,255)
green = (0,225,0)
black = (0,0,0)
white = (255,255,255)

Game_mode()

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == ord("1"):
        if  not Start:
            Start = True
        else:
            Start = False

    elif key == ord("2"):
        Game_mode()
    elif key == ord("3"):
        break
    
    up_line = cv2.getTrackbarPos("L_cima","Resultado")
    down_line = cv2.getTrackbarPos("L_baixo","Resultado")
    val_walk = cv2.getTrackbarPos("Andar","Resultado")
    val_run = cv2.getTrackbarPos("Correr","Resultado")

    success,img = video.read()
    img = cv2.flip(img, 1)  

    #redicionamento da imagem
    width = img.shape[1]
    height = img.shape[0]
    proportion = float(height/width)
    newWidth = 800
    newHeight = int(proportion * newWidth)
    newSize = (newWidth, newHeight)
    img = cv2.resize(img, newSize, interpolation= cv2.INTER_AREA)

    videoRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)# convertendo a imagem para RGB
    results = PoseD.process(videoRGB)# Resultados da detecção
    points = results.pose_landmarks #extrair os pontos e as coordenadas do corpo
    mp_draw.draw_landmarks(img,points,pose.POSE_CONNECTIONS) # desenhar os pontos(imagem, pontos)
    h,w,_ = img.shape #tamnaho da imagem
    

    if Start and valMario and points:
        screentxt.Text(img,"Comecou",(52,50),size=0.5,color=green)

        #Ombro
        Ry_shoulder = int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].y*h)#Coordenada y do ombro direito
        Rx_shoulder = int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].x*w)#Coordenada x do ombro direito
        Ly_shoulder = int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].y*h)#Coordenada y do ombro esquerdo
        Lx_shoulder = int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].x*w)#Coordenada x do ombro esquerdo
        #Quadril
        Ly_hip = int(results.pose_landmarks.landmark[pose.PoseLandmark.LEFT_HIP].y*h)#Coordenada x do quadril esquerdo
        Ry_hip = int(results.pose_landmarks.landmark[pose.PoseLandmark.RIGHT_HIP].y*h)#Coordenada y do quadril direito
        #Mão
        Ly_hand = int(points.landmark[pose.PoseLandmark.LEFT_WRIST].y*h)#Coordenada y da mao esquerda
        Lx_hand = int(points.landmark[pose.PoseLandmark.LEFT_WRIST].x*w)#Coordenada x da mao direita
        Ry_hand = int(points.landmark[pose.PoseLandmark.RIGHT_WRIST].y*h)#Coordenada y da mao esquerda
        Rx_hand = int(points.landmark[pose.PoseLandmark.RIGHT_WRIST].x*w)#Coordenada x da mao esquerda
        #boca
        Ly_mouth = int(points.landmark[pose.PoseLandmark.MOUTH_LEFT].y*h)#Coordenada y do lado esquerdo da boca
        Ry_mouth = int(points.landmark[pose.PoseLandmark.MOUTH_RIGHT].y*h)#Coordenada y do lado direito da boa
        #joelho
        Ly_knee = int(points.landmark[pose.PoseLandmark.LEFT_KNEE].y*h) #coordenada y do joelho esquerdo
        Ry_knee = int(points.landmark[pose.PoseLandmark.RIGHT_KNEE].y*h) #Coordenada y do joelho direito

        #Variavel para colocar a coordenadas das linha que seguem os ombros
        Ombro_esquerdo = Lx_shoulder + val_walk
        Ombro_direito = Rx_shoulder - val_walk         
                
         #Cria as linhas para seguir os ombros
        screentxt.Line_Maker(img,Ombro_esquerdo,0,Ombro_esquerdo,h,green)
        screentxt.Line_Maker(img,Ombro_direito,0,Ombro_direito,h,red)
                
        Mario_up(Ry_hip,Ly_hip,down_line)
        go_down(Ry_shoulder,Ly_shoulder,up_line)
        Mario_run(Rx_shoulder,Rx_hand,Lx_shoulder,Lx_hand,val_walk,val_run)
        go_right(Rx_shoulder,Rx_hand,val_walk)
        go_left(Lx_shoulder,Lx_hand,val_walk)
        look_up(Ly_mouth,Ry_mouth,Ly_hand,Ry_hand)

    elif Start and valDino and points:
        screentxt.Text(img,"Comecou",(52,50),size=0.5,color=green)
        #Ombro
        Ry_shoulder = int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].y*h)#Coordenada y do ombro direito
        Ly_shoulder = int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].y*h)#Coordenada y do ombro esquerdo
        #Quadril
        Ly_hip = int(results.pose_landmarks.landmark[pose.PoseLandmark.LEFT_HIP].y*h)#Coordenada x do quadril
        Ry_hip = int(results.pose_landmarks.landmark[pose.PoseLandmark.RIGHT_HIP].y*h)#Coordenada y do quadril

        go_up(Ry_hip,Ly_hip,down_line)
        go_down(Ry_shoulder,Ly_shoulder,up_line)
    elif valDino and Start or valMario and Start:
        pass
    elif valDino != True and valMario != True:   
        Game_mode()

    screentxt.Line_Maker(img,0,down_line,w,down_line,yellow)
    screentxt.Line_Maker(img,0,up_line,w,up_line,blue)
    screentxt.Coordinates(img,newWidth,newWidth,color=red)#Mostra as coordenadas do eixo X

    screentxt.Text(img, "1: Comecar/parar",(50,550), size=0.5,color = black)
    screentxt.Text(img, "2: Modo de jogo",(350,550), size=0.5,color = black)
    screentxt.Text(img, "3: Encerrar",(550,550), size=0.5,color = black)

    cv2.imshow('Resultado',img)#mostrar imagem na tela

video.release()
cv2.destroyAllWindows()