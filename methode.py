# Créé par PIERRE.PELLEROT, le 12/03/2023
"""Ce fichier contient différentes fonctions et constante utilisées fréquement"""
import pygame as pg
from random import randint


"""Constantes"""

"""couleur"""
BLACK=(0,0,0)
WHITE=(255,255,255)
RED=(255,0,0)
BLUE=(0,0,255)
GREEN=(0,255,0)
YELLOW=(255,255,0)
ORANGE=(255,127,0)
CYAN=(0,255,255)
GREY=(100,100,100)
GREY2=(200,200,200)
PURPLE= (200,0,255)

"""Liste des mois"""
list_week_day=[0,'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
list_month=[0,'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Aout', 'Septembre', 'Octobre', 'Novembre', 'Décembre']





def ecrire(screen, texte, position=(0,0), color=(0,0,0), taille =30, police='calibri',simulation=False):
    font= pg.font.SysFont(police, int(taille), True)
    rendu=font.render(str(texte),1,color)
    dim=rendu.get_rect()
    if simulation:
        return dim[2],dim[3]
    screen.blit(rendu,position)

    return dim[2],dim[3]

def write_long_text(screen, texte, position=(0,0), color=(0,0,0), taille =30, police='calibri'):
    """Ecrit un texte sur plusieurs lignes, à séparer par ' \n ' """

    for  i in range(len(texte.splitlines())):
        ecrire(screen,texte.splitlines()[i],[position[0], position[1]+taille*i],color, taille, police)


def mouse_on(object, taille_object=[64,64]):
        position_souris=pg.mouse.get_pos()
        position_object=[object.x, object.y]
        try:
            taille_object=[object.taille_x, object.taille_y]
        except:
            pass

        for i in range(position_object[0],position_object[0]+taille_object[0]):
            for j in range(position_object[1],position_object[1]+taille_object[1]):

                if i==position_souris[0] and j==position_souris[1]:
                    return True

        return False

def point_in( coordonnees, objet, taille_objet=[64,64]):
    """Vérifie si les coordonnees rentrées appartiennent à l'objet"""

    if type(objet)==list or type(objet)==tuple:
        for i in range(int(objet[0]),int(objet[0])+int(taille_objet[0])):
            for j in range(int(objet[1]),int(objet[1])+int(taille_objet[1])):

                if i==coordonnees[0] and j==coordonnees[1]:
                    return True

    elif type(objet)!=int:



        objet_c=[objet.c_collision[0], objet.c_collision[1]]
        try:
           taille_objet=[objet.t_collision[0],objet.t_collision[1]]
        except:

            pass
        for i in range(objet_c[0],objet_c[0]+taille_objet[0]):
            for j in range(objet_c[1],objet_c[1]+taille_objet[1]):

                if i==coordonnees[0] and j==coordonnees[1]:
                    return True

    return False


def mouse_in( position_object, taille_object=[64,64]):

    position_souris=pg.mouse.get_pos()
    if point_in(position_souris,position_object,taille_object):
        return True
    return False

def click_in(click, position, taille_object=[64,64], pos=False):

    if type(position[0]) == list or type(position[0]) == tuple :
        if click:
            if mouse_in(position[0],position[1]):
                return True
        return False
    else:
        if click:
            if mouse_in(position,taille_object):
                return True
        return False


def ligne( screen , pos , long , color=(0,0,0) , larg=1):
    pg.draw.rect(screen, color, (pos[0],pos[1],long,larg))

def colonne(screen, pos, long,color=(0,0,0),larg=1):
    ligne(screen, pos, larg,color,long)

def button(screen, text, dim, button_color=(255,255,255), text_color=(0,0,0),  **args):
    font='calibri'
    if 'font' in args.keys():
        font = args['font']

    color2 = None
    if 'color2' in args.keys():
        color2 = args['color2']

    border=0
    if 'border' in args.keys():
        border = args['border']

    border_color=(0,0,0)
    if 'border_color' in args.keys():
        border_color = args['border_color']

    size_text=0
    if 'size_text' in args.keys():
        size_text = args["size_text"]

    center=True
    if "center" in args.keys():
        center = args["center"]

    gradation = False
    if 'gradation' in args.keys():
        gradation = args['gradation']
    if size_text==0:

        size_text=dim[3]-2
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)

        if long_texte[0]>=dim[2]-border*2:
            long_texte=ecrire(screen,text,(0),taille=10,simulation=True, police=font)

            size_text=dim[2]*10//long_texte[0]-1
            long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)



    if color2 == None:
        rect(screen,(dim[0],dim[1]),(dim[2],dim[3]),button_color,border,border_color)
    else:
        if not gradation:
            height= dim[3]//2
            rect(screen,(dim[0],dim[1]),(dim[2],height),button_color,0,border_color)
            new_pos = dim[1]+height
            height = dim[3]-height
            rect(screen,(dim[0],new_pos),(dim[2],height),color2,0,border_color)
            if border > 0:
                rect(screen, (dim[0],dim[1]),(dim[2],dim[3]), border_color, full = border)
            del new_pos, height

        else:
            color_difference = [
            (color2[0]-button_color[0])/dim[3],
            (color2[1]-button_color[1])/dim[3],
            (color2[2]-button_color[2])/dim[3]
            ]
            for i in range(dim[3]):
                icolor = (
                abs(int(button_color[0]+color_difference[0]*i)),
                abs(int(button_color[1]+color_difference[1]*i)),
                abs(int(button_color[2]+color_difference[2]*i))
                )
                try:
                    ligne(screen,(dim[0], dim[1]+i), dim[2], icolor)
                except:
                    raise ValueError(icolor)

            if border > 0:
                rect(screen, (dim[0],dim[1]),(dim[2],dim[3]), border_color, full = border)



    long_texte=ecrire(screen,text,color=text_color,taille=size_text,simulation=True, police=font)

    if long_texte[1]>=dim[3]:

        size_text=dim[3]-2
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)

    if long_texte[0]>=dim[2]-border*2:
        long_texte=ecrire(screen,text,(0),taille=10,simulation=True, police=font)

        size_text=dim[2]*10//long_texte[0]-1
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)



    if center:
        pos=( dim[0] + dim[2] / 2 - long_texte[0] / 2 + border  ,  dim[1] + dim[3] / 2 - long_texte[1] / 2 + border +1 )  #centrage du texte
    else:
        pos=(dim[0], dim[1] + dim[3] / 2 - long_texte[1] / 2 + border +1) #centrage que en hauteur

    ecrire(screen,text,pos,text_color,size_text, police=font)

    return (dim[0],dim[1]) , (dim[2],dim[3])


def button_gst(screen, text, dim,  border=0 ,size_text=0, **args):
    font='calibri'
    if 'font' in args.keys():
        font = args['font']

    if size_text==0:

        size_text=dim[3]-2
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)

        if long_texte[0]>=dim[2]-border*2:
            long_texte=ecrire(screen,text,(0),taille=10,simulation=True, police=font)

            size_text=dim[2]*10//long_texte[0]-1
            long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)


    long_texte=ecrire(screen,text,taille=size_text,simulation=True, police=font)

    if long_texte[1]>=dim[3]:

        size_text=dim[3]-2
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)

    if long_texte[0]>=dim[2]-border*2:
        long_texte=ecrire(screen,text,(0),taille=10,simulation=True, police=font)

        size_text=dim[2]*10//long_texte[0]-1
        long_texte=ecrire(screen,text,(0),taille=size_text,simulation=True, police=font)





    return size_text






def rect(screen,pos,dim,color,border=0,border_color=(0,0,0),full=-1):
    if full<=0:
        pg.draw.rect(screen,color,(pos[0]+border,pos[1]+border,dim[0]-border*2,dim[1]-border*2))
        if border>0:
            ligne(screen,pos,dim[0],border_color,border)
            ligne(screen,(pos[0],pos[1]+dim[1]-border),dim[0],border_color,border)
            colonne(screen,pos,dim[1]-border,border_color,border)
            colonne(screen,(pos[0]+dim[0]-border,pos[1]+border),dim[1]-border,border_color,border)
    else:
        pg.draw.rect(screen,color,(pos[0]+border,pos[1]+border,dim[0]-border*2,dim[1]-border*2),full)

def probabilité(prob=0.5):
        """Probabilité sur 1. Minimum 0.001"""
        nb=randint(0,1000)
        if nb>(prob*1000):
            return False
        else :

            return True

def in_liste(liste, value,indice=False):
    """
    Check if value is in the list and return True or False
     ---using dichotomie methode---
    If indice parameter is True then return the indice of the first value
    """
    start=0
    end=len(liste)-1

    while start<=end:
        m=(start+end)//2
        if liste[m]<value:
            start=m+1
        elif liste[m]>value:
            end=m-1
        else:
            if indice:
                while liste[m-1]==value:
                    m-=1
                return m
            return True
    if indice:
        if liste[m]<value:
            return m+1
        if liste[m]>value:
            return m
    return False

def sum(list):
    s=0
    for i in range(len(list)):
        s+=list[i]

    return s

def average(list):
    if len(list)>0:
        return sum(list)/len(list)
    else: return 0

def write_value(value):
    if (value>1000 and value<1000000) or (value<-1000 and value>-1000000):
        text_value=str(int(value//1000))+'K'
        if len(text_value)==2:
            text_value=text_value[0]+"."+str(value//100)[1]+'K'

    elif value>1000000 and value<1000000000 or (value<-1000000 and value>-1000000000):
        text_value=str(int(value//1000000))+'M'
        if len(text_value)==2:
            text_value=text_value[0]+"."+str(value//100000)[1]+'M'


    elif value>1000000000 or value<-1000000000:
        text_value=str(int(value//1000000000))+'B'
    else:
        text_value=str(int(value))


    return text_value

def minimum(tab, index=False):
    min=tab[0]
    id=0
    for i in range(1,len(tab)):
        if min>tab[i]:
            min=tab[i]
            id=i
    if index:
        return min, id
    return min

def sort_by_gen(player):
    return player.gen

def packaging(self,object):
    if type(object) == list:
        copy_list=[]
        for i in range(len(object)):

            copy_list.append(packaging(self,object[i]))
            """if type(object[i])==list:

                copy_list_1=[]
                for j in range(len(object[i])):

                    if type(object[i][j])==classmethod:

                        copy_list_1.append(str(object[i][j]))

                    elif type(object[i][j])==list:

                        copy_list_2=[]
                        for k in range(len(object[i][j])):
                            if type(object[i][j][k])==classmethod:

                                copy_list_2.append(str(object[i][j][k]))

                            else:

                                copy_list_2.append(object[i][j][k])
                        copy_list_1.append(copy_list_2)


                    else:
                        copy_list_1.append(object[i][j])
                copy_list.append(copy_list_1)

            elif type(object[i])==classmethod:
                copy_list.append(str(object[i]))

            else:
                copy_list.append(object[i])"""

        return copy_list

    elif type(object)==self.__class__:
        #print(object)
        return str(object)

    else:
        #print(type(object))
        return object

def diminute_light(screen, relation=0.5):

    dim=screen.get_size()

    for i in range(dim[0]):
        for j in range(dim[1]):

            color=screen.get_at((i,j))
            color=[color[0]*relation,color[1]*relation,color[2]*relation]

            screen.set_at((i,j),color)

def increase_light(screen, position, relation=0.5):

    dimension= position[1]
    position=position[0]

    dimension=[int(dimension[0]), int(dimension[1])]
    position=[int(position[0]),int(position[1])]


    for i in range(position[0],position[0]+dimension[0]):
        for j in range(position[1],position[1]+dimension[1]):

            color=screen.get_at((i,j))
            color=[color[0]/relation,color[1]/relation,color[2]/relation]

            screen.set_at((i,j),color)




def get_number_of_day(month:int,year=None):
    """get_number_of_day(month:int): return the number of day in the month
        index of month: from 1 for January to 12 for december
    >>>get_number_of_day(1)
    31
    """
    if type(month)==int and month>=1 and month <= 12:
        if month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12:
            return 31
        elif month==2:
            if year==None:
                return 29
            elif year%4==0:
                return 29
            else:
                return 28
        else:
            return 30
    else:
        raise Exception("Invalid month"+str(month))


def get_date(date:list, year:int) -> str:
    """get_date(date:list): return the date in string according to JJ/MM/AAAA
        date[0] -> month(int) from 1 for January to 12 for december;
        date[1] -> day(int) from 1 to 31;
    >>>get_date([3,26], 2026)
    '26/03/2026'
    """
    if type(date)==list and type(year)==int:
        if date[1]>get_number_of_day(date[0],year):
            raise Exception("Invalid date")
        date_str=str(date[1]) +"/"+str(date[0]) +"/" +str(year)
        if len(str(date[1]))==1:
            date_str="0"+date_str
        if len(str(date[0]))==1:
            date_str=date_str[:3]+"0"+date_str[3:]
        return date_str
    else:
        raise Exception("Invalid date")

def is_bisextile(year:int):
    return year%4==0

def get_date_str(date:list) -> str:
    """get_date(date:list): return the date in string with the number of the day and the month in letter
        date[0] -> month(int) from 1 for January to 12 for december;
        date[1] -> day(int) from 1 to 31;
    >>>get_date([3,26])
    '26 Mars'
    """
    if type(date)==list :
        if date[1]>get_number_of_day(date[0]):
            raise Exception("Invalid date"+str(date))
        return str(date[1]) + " "+ str(list_month[date[0]])
    else:
        raise Exception("Invalid date")

def cut_line(text, reverse = False):
    for i in range(len(text)-1):
        if text[i]=="\n":
            if reverse:
                return text[i+1:]
            return text[:i]

    return text

def search_caractere(text, caractere):
    for i in range(len(text)):
        if text[i] == caractere:
            return i
    return False

