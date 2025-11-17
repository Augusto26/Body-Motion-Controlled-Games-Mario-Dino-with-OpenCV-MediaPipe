import cv2
import mediapipe as mp
from pynput.keyboard import Controller, Key
import math
import numpy as np

import screentxt
import menu

def distance(val1,val2): # funcao que calcula a distancia entre dois pontos na tela
    dist = math.hypot(val1-val2)
    return(int(dist))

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
cv2.resizeWindow('Resultado',900, 150)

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

game = menu.open_menu()

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == ord("1"):
        if  not Start:
            Start = True
        else:
            Start = False
    elif key == ord("2"):
        game = menu.open_menu()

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
    

    if Start and game == "mario" and points:
        screentxt.Text(img,"Mario Started",(52,50),size=0.5,color=green)

        #Ombro
        Shoulders = np.array([
            [int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].x * w),
            int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].y * h)],

            [int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].x * w),
            int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].y * h)]
        ])
        # [ [Rx, Ry],
        # [Lx, Ly] ]
        Hips = np.array([
            [int(results.pose_landmarks.landmark[pose.PoseLandmark.RIGHT_HIP].x * w),
            int(results.pose_landmarks.landmark[pose.PoseLandmark.RIGHT_HIP].y * h)],

            [int(results.pose_landmarks.landmark[pose.PoseLandmark.LEFT_HIP].x * w),
            int(results.pose_landmarks.landmark[pose.PoseLandmark.LEFT_HIP].y * h)]
        ])
        # [ [Rx_hip, Ry_hip],
        # [Lx_hip, Ly_hip] ]
        
        #Mão
        Hands = np.array([
            [int(points.landmark[pose.PoseLandmark.RIGHT_WRIST].x * w),
            int(points.landmark[pose.PoseLandmark.RIGHT_WRIST].y * h)],

            [int(points.landmark[pose.PoseLandmark.LEFT_WRIST].x * w),
            int(points.landmark[pose.PoseLandmark.LEFT_WRIST].y * h)]
        ])
        # [ [Rx_hand, Ry_hand],
        #   [Lx_hand, Ly_hand] ]
        Mouth = np.array([
            [int(points.landmark[pose.PoseLandmark.MOUTH_RIGHT].y * h)], 
            [int(points.landmark[pose.PoseLandmark.MOUTH_LEFT].y * h)]    
        ])
        # [ [Ry_mouth],
        #   [Ly_mouth] ]
        Knees = np.array([
            [int(points.landmark[pose.PoseLandmark.RIGHT_KNEE].y * h)],
            [int(points.landmark[pose.PoseLandmark.LEFT_KNEE].y * h)]
        ])
        # [ [Ry_knee],
        #   [Ly_knee] ]

        # Ombros deslocados
        Ombro_esquerdo = Shoulders[1,0] + val_walk
        Ombro_direito  = Shoulders[0,0] - val_walk

        # Linhas nos ombros
        screentxt.Line_Maker(img, Ombro_esquerdo, 0, Ombro_esquerdo, h, green)
        screentxt.Line_Maker(img, Ombro_direito,  0, Ombro_direito,  h, red)

        # Ações do Mario / jogabilidade
        Mario_up(Hips[0,1], Hips[1,1], down_line)
        go_down(Shoulders[0,1], Shoulders[1,1], up_line)

        Mario_run(
            Shoulders[0,0], Hands[0,0],
            Shoulders[1,0], Hands[1,0],
            val_walk, val_run
        )

        go_right(Shoulders[0,0], Hands[0,0], val_walk)
        go_left(Shoulders[1,0],  Hands[1,0], val_walk)

        look_up(
            Mouth[1,0], Mouth[0,0],   # Ly_mouth, Ry_mouth
            Hands[1,1], Hands[0,1]    # Ly_hand, Ry_hand
        )

    elif Start and game == "dino" and points:
        screentxt.Text(img,"Dino Started",(52,50),size=0.5,color=green)
        Shoulders = np.array([
            [0, int(points.landmark[pose.PoseLandmark.RIGHT_SHOULDER].y * h)],
            [0, int(points.landmark[pose.PoseLandmark.LEFT_SHOULDER].y * h)]
        ])

        hip = np.array([
            [0, int(results.pose_landmarks.landmark[pose.PoseLandmark.RIGHT_HIP].y * h)],
            [0, int(results.pose_landmarks.landmark[pose.PoseLandmark.LEFT_HIP].y * h)]
        ])

        go_up(hip[0,1], hip[1,1], down_line)
        go_down(Shoulders[0,1], Shoulders[1,1], up_line)

    
    screentxt.Line_Maker(img,0,down_line,w,down_line,yellow)
    screentxt.Line_Maker(img,0,up_line,w,up_line,blue)
    screentxt.Coordinates(img,newWidth,newWidth,color=red)#Mostra as coordenadas do eixo X

    screentxt.Text(img, "1: Comecar/parar",(50,550), size=0.5,color = black)
    screentxt.Text(img, "2: Modo de jogo",(350,550), size=0.5,color = black)
    screentxt.Text(img, "3: Encerrar",(550,550), size=0.5,color = black)

    cv2.imshow('Resultado',img)#mostrar imagem na tela

video.release()
cv2.destroyAllWindows()