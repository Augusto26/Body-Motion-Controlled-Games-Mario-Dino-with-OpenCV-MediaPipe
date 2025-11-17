import customtkinter
from tkinter import PhotoImage

def Mario_mode():
    global game
    game = "mario" 
    window.destroy()

def Dino_mode():
    global game
    game = "dino"
    window.destroy()

def open_menu():
    global game
    game = "nada"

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
    return game