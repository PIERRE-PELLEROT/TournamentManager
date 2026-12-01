# Créé par PIERRE.PELLEROT, le 22/09/2022 en Python 3.7
import pygame as pg

import time

def event(inputs, SCR_SIZE):
    new_screen = False

    inputs={

    "x":False,
    "a":False,
    "z":False,
    "escape":False,
    "click_gauche":False,
    "space":False,
    "tab":False,
    "page_up":False,
    "page_down":False,
    "p":False,
    "touche_presse":"",
    "enter":False,
    "backspace":False,
    "quit": False,
    "f":False,
    "ctrl": False,
    }


    for event in pg.event.get():

            if event.type == pg.QUIT:
                inputs['quit'] = True


            elif event.type == pg.KEYDOWN:


                if event.key==pg.K_RETURN:
                    inputs["enter"]=True

                if event.key==pg.K_BACKSPACE:
                    inputs["backspace"]=True


                if event.key==pg.K_x:

                    inputs["x"]=True

                if event.key==pg.K_q:

                    inputs["a"]=True

                if event.key==pg.K_w:

                    inputs["z"]=True

                if event.key == pg.K_f:
                    inputs['f'] = True

                if event.key== pg.K_SPACE:
                    inputs["space"]=True
                if event.key==pg.K_TAB:
                    inputs["tab"]=True

                if event.key==pg.K_PAGEUP:
                    inputs["page_up"]=True
                if event.key==pg.K_PAGEDOWN:
                    inputs["page_down"]=True
                if event.key==pg.K_p:
                    inputs["p"]=True
                if event.key==306:
                    #print('ok')
                    inputs["ctrl"]=True
                inputs["touche_presse"]=event.unicode

                if event.key==pg.K_ESCAPE :

                    inputs["escape"]=True






            elif event.type ==pg.MOUSEBUTTONDOWN:
                inputs["click_gauche"]=True

            elif event.type == pg.VIDEORESIZE:
                print(event.size)
                SCR_SIZE = event.size
                new_screen = True
    return inputs, SCR_SIZE, new_screen







