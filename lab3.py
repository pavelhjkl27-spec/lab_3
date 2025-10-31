from tkinter import *
from random import choice
import string
import pygame

root = Tk()

root.title('Генератор ключа')

cv = Canvas(root, width=1280, height=800)
cv.pack()

def key():
    val = en.get()
    if len(val) == 6:
        alp = string.ascii_uppercase

        block_1 = list(val[3:])
        block_2 = list(val[:3])

        result = []
        sm = 0
        for i in range(2):
            res = ''
            if i == 0: c = block_1
            else: c = block_2

            for j in range(3):
                a = choice(c)
                c.remove(a)
                res += a
            sm += int(res)
            for j in range(2):
                res += choice(alp)
            result.append(res)

        result.append(str(sm).zfill(4))

        tx = Label(root, text='-'.join(result), font=('Arial', 20), width=17, bg='white', anchor='w')
        cv.create_window(640, 400, anchor='center', window=tx)
    else:
        tx = Label(root, text='Ошибка!', font=('Arial', 20), width=17, bg='white', anchor='w')
        cv.create_window(640, 400, anchor='center', window=tx)

img = PhotoImage(file='mine (1).png')
cv.create_image(0, 0, image=img, anchor='nw')

cv.create_text(640, 220, anchor='center', text='Генерация ключа', font=('Arial', 30))
cv.create_text(475, 325, anchor='e', text='Введите число:', font=('Arial', 15))
cv.create_text(475, 400, anchor='e', text='Ваш ключ:', font=('Arial', 15))

en = Entry(root, font=('Arial', 20), width=18)
cv.create_window(640, 325, window=en, anchor='center')

text = Label(root, text='', font=('Arial', 20), width=17, bg='white', anchor='w')
cv.create_window(640, 400, anchor='center', window=text)

btn = Button(root, text='create', font=('Arial', 15), command=key)
cv.create_window(800, 325, anchor='w', window=btn)

pygame.mixer.init()

pygame.mixer.music.load('Minecraft — Mice on venus 8 bit (www.lightaudio.ru).mp3')
pygame.mixer.music.play()


root.mainloop()