# Créé par PIERRE.PELLEROT, le 11/12/2022 en Python 3.7
import pygame as pg

pg.mixer.init()
class SoundManager():
    #def __init__(self):
    #    self.
    sounds={
        'done':'done.mp3',
        'error':'error.mp3',
            }


    def play(music):
        pg.mixer.music.load(SoundManager.sounds[music])
        pg.mixer.music.play()