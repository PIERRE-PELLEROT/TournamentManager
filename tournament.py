# Créé par PIERRE.PELLEROT, le 20/12/2023 en Python 3.7
import pygame
from methode import *
from event import event
from additionals_classes import *
from random import randint
from saves import *
from datetime import datetime
"""x = 0
y = 0
import os
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (x,y)"""
pygame.init()
screen = pygame.display.set_mode((1000,599),flags = pygame.RESIZABLE)
clock = pygame.time.Clock()
clock_speed = 60

t = [Team('COLSG 2'),
Team('COLSG 1'),
Team('Oizé-Cérans 2'),
Team('US Guécélard 1'),
Team('Mayet 1'),
Team('Moncé'),
Team('Oizé-Cérans 1'),
Team('US Guécélard 2'),
Team('Ecommoy 1'),
Team('Ecommoy 2'),
Team('Oizé-Cérans 3'),
Team('Aune'),
Team('Mayet 2'),
Team('Moncé 2'),
Team('Aune 2'),
Team('La suze')]
class Main:

    def __init__(self, screen, team):

        self.SCR_SIZE = screen.get_size()
        self.page = 0
        self.running = True
        self.inputs = {}
        self.type_screen = None
        self.team = team

        list_groups = create_groups1(team, 4)

        self.group_A = Groups('A', list_groups[0])
        self.group_B = Groups('B', list_groups[1])
        self.group_C = Groups('C', list_groups[2])
        self.group_D = Groups('D', list_groups[3])
        self.groups = [self.group_A, self.group_B, self.group_C, self.group_D]
        self.u11_tournament = Tournament('U11', self.groups)
        #        self.u11_tournament.create_calendar(Hour(10,0),10,2)
        del self.group_A, self.group_B, self.group_C, self.group_D

        list_groups = create_groups1(team, 4)


        self.group_A = Groups('A', list_groups[0])
        self.group_B = Groups('B', list_groups[1])
        self.group_C = Groups('C', list_groups[2])
        self.group_D = Groups('D', list_groups[3])
        self.groups = [self.group_A, self.group_B, self.group_C, self.group_D]
        self.u9_tournament = Tournament('U9', self.groups)
        #self.u9_tournament.create_calendar(Hour(10,0),10,2)
        del self.group_A, self.group_B, self.group_C, self.group_D


        self.edit = Edit(self, self.u11_tournament, self.u9_tournament)
        self.time_screen = 10      #time between the two screen
        self.current_tournament = self.u11_tournament
        self.displaying = 'u11'
        self.load_tournaments()
    def _step_(self, screen):
        """
        """
        if self.page == 0:
            self._draw_(screen)
            if self.type_screen == None:
                if click_in(self.inputs['click_gauche'], self.edit_button):
                    self.type_screen = 'EDIT'
                    del self.view_button
                    del self.edit_button
                    del self.create_button
                elif click_in(self.inputs['click_gauche'], self.view_button):
                    self.type_screen = 'VIEW'
                    self.display = 'ranking'
                    self.already_draw = False
                    self.counter = clock_speed * self.time_screen
                    self.displaying = 'u11'
                    self.display_type = 'morning'
                    self.current_tournament = self.u11_tournament
                    del self.view_button
                    del self.edit_button
                    del self.create_button
                elif click_in(self.inputs['click_gauche'], self.create_button):
                    self.type_screen = 'CREATE'
                    del self.view_button
                    del self.edit_button
                    del self.create_button
                    self.create = Create(self, t)
            elif self.inputs['escape'] or self.inputs['quit']:
                self.running = False
            elif self.type_screen == 'EDIT':
                self.edit._step_(screen)
            elif self.type_screen == 'CREATE':
                self.create._step_(screen)

            elif self.inputs['space']:

                random_groups(self.u11_tournament)




            elif self.type_screen == 'VIEW':
                if self.inputs['x']:
                    if self.displaying == 'u11':
                        self.displaying = 'u9'
                    elif self.displaying == 'u9':
                        self.displaying = 'u11'
                self.counter -= 1
                if self.counter == 0:
                    self.load_tournaments()
                    self.counter = clock_speed * self.time_screen
                    if self.current_tournament.displaying == 'morning':
                        if self.display == 'ranking':

                            self.display = 'games'
                            self.already_draw = False
                        elif self.display == 'games':
                            self.already_draw = False

                            self.display = 'ranking'
                    elif self.current_tournament.displaying == 'afternoon':
                        if self.display == 'table':

                            self.display = 'games'
                            self.already_draw = False
                        elif self.display == 'games':
                            self.already_draw = False

                            self.display = 'table'
            if self.inputs['a']:
                if self.type_screen == 'EDIT':
                    self.type_screen = 'VIEW'
                    self.display = 'ranking'
                    self.already_draw = False
                    self.counter = clock_speed * self.time_screen
                    self.load_tournaments()
                elif self.type_screen == 'VIEW':
                    self.type_screen = 'EDIT'
    def _draw_(self, screen):
        if self.type_screen == None:
            screen.fill(RED)
            self.edit_button = button(screen, 'EDIT', (0,0,128,64),border = 1)
            self.view_button = button(screen, 'VIEW', (0,64,128,64),border = 1)
            self.create_button = button(screen, 'CREATE', (0,128,128,64),border = 1)
        else:
            if self.type_screen == 'VIEW':
                time = datetime.now().time().isoformat()[:5]
                size = [self.SCR_SIZE[0]//10, self.SCR_SIZE[1]//20]
                dim= [self.SCR_SIZE[0]//2 - size[0]//2, 0] + size
                button(screen, time, dim, BLUE, border = 1, color2 = WHITE, gradation = True)
                del dim, size
                if not self.already_draw:
                    screen.fill((200,0,0))

                    try:
                        if self.current_tournament.displaying == 'morning':
                            if self.display == 'ranking':

                                list_groups = self.current_tournament.groups

                                #get number of team max by group
                                list_team_by_group = []
                                for i in range(len(list_groups)):
                                    list_team_by_group.append(
                                    list_groups[i].ranking
                                    )
                                team_by_group = max_len(list_team_by_group)

                                if len(list_groups)==4:
                                    positions = []

                                    dimentions = []
                                    pos = [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20*2]
                                    positions.append(pos)
                                    size = [self.SCR_SIZE[0]//10*4, self.SCR_SIZE[1]//10*4]
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [self.SCR_SIZE[0]//20*11, self.SCR_SIZE[1]//20*2]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20*11]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [self.SCR_SIZE[0]//20*11, self.SCR_SIZE[1]//20*11]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                if len(list_groups)==3:

                                    positions = []

                                    dimentions = []
                                    pos = [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20*2]
                                    positions.append(pos)
                                    size = [self.SCR_SIZE[0]//10*4, self.SCR_SIZE[1]//10*4]
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [self.SCR_SIZE[0]//20*11, self.SCR_SIZE[1]//20*2]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [self.SCR_SIZE[0]//2 - size[0]//2, self.SCR_SIZE[1]//20*11]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                if len(list_groups)==2:

                                    positions = []

                                    dimentions = []
                                    pos = [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20]
                                    positions.append(pos)
                                    size = [self.SCR_SIZE[0]//20*8, self.SCR_SIZE[1]//20*18]
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])

                                    pos = [pos[0]+size[0]+self.SCR_SIZE[0]//20*2, self.SCR_SIZE[1]//20]
                                    positions.append(pos)
                                    dimentions.append([pos[0]-10, pos[1]-10, int(size[0]+20), size[1]+20])




                                dim = dimentions
                                pos = positions
                                for i in range(len(list_groups)):

                                    rect(screen, dim[i][:2], dim[i][2:], YELLOW, border = 1)
                                    list_groups[i].draw_ranking(screen, pos[i], size, team_by_group)

                                self.already_draw= True
                                x=ecrire(screen, 'U11',taille = 80, simulation = True)
                                pos = [self.SCR_SIZE[0]//2-x[0]//2, self.SCR_SIZE[1]//2-x[1]//2]

                            elif self.display == 'games':
                                if len(self.current_tournament.fields) == 2:
                                    size = [self.SCR_SIZE[0]//26* 11, self.SCR_SIZE[1]//20 * 18]
                                    pos = [
                                    [self.SCR_SIZE[0]//26, self.SCR_SIZE[1]//2-size[1]//2],
                                    [self.SCR_SIZE[0]//26 + self.SCR_SIZE[0]//2, self.SCR_SIZE[1]//2-size[1]//2]
                                    ]
                                    print(self.SCR_SIZE)

                                elif len(self.current_tournament.fields) == 4:
                                    pos = [
                                [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20],
                                [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20*11],
                                [self.SCR_SIZE[0]//20 + self.SCR_SIZE[0]//2, self.SCR_SIZE[1]//20],
                                [self.SCR_SIZE[0]//20+ self.SCR_SIZE[0]//2, self.SCR_SIZE[1]//20*11]
                                    ]
                                    size = [self.SCR_SIZE[0]//20* 8, self.SCR_SIZE[1]//20 * 8]

                                list_calendar = []
                                for i in range(len(self.current_tournament.fields)):
                                    list_calendar.append(
                                    self.current_tournament.fields[i].get_length_calendar('morning')
                                    )
                                number_of_game_max = max_len(list_calendar)

                                for i in range(len(self.current_tournament.fields)):
                                    self.current_tournament.fields[i]._draw_calendar_(screen, pos[i], size, 'morning', number_of_game_max )

                                self.already_draw= True

                            else:
                                self.display = 'ranking'

                        elif self.current_tournament.displaying == 'afternoon':
                            if self.display == 'table':
                                pos = [self.SCR_SIZE[0]//30, self.SCR_SIZE[1]//20]
                                size = [self.SCR_SIZE[0]//30* 28, self.SCR_SIZE[1]//20 * 18]
                                self.current_tournament._draw_final_stage_(screen, pos, size)
                                self.already_draw= True
                            elif self.display == 'games':
                                list_calendar = []
                                for i in range(len(self.current_tournament.fields)):
                                    list_calendar.append(
                                    self.current_tournament.fields[i].get_length_calendar('afternoon')
                                    )
                                number_of_game_max = max_len(list_calendar)

                                pos = [self.SCR_SIZE[0]//20, self.SCR_SIZE[1]//20]
                                size = [self.SCR_SIZE[0]//20* 8, self.SCR_SIZE[1]//20 * 18]
                                self.current_tournament.fields[0]._draw_calendar_(screen, pos, size, 'afternoon', number_of_game_max)

                                pos = [self.SCR_SIZE[0]//20 + self.SCR_SIZE[0]//2, self.SCR_SIZE[1]//20]
                                self.current_tournament.fields[1]._draw_calendar_(screen, pos, size, 'afternoon', number_of_game_max)
                                self.already_draw= True
                            else:
                                self.display = 'table'
                    except : raise ValueError(self.current_tournament.__dict__)


    def load_tournaments(self):
        u11 = load_tournament()
        u9 = load_tournament_u9()
        if self.displaying == 'u11':
            self.current_tournament = u11
        elif self.displaying == 'U9':
            self.current_tournament = u9
        self.u11_tournament = u11
        self.edit.u11_tournament = u11
        self.u9_tournament = u9
        self.edit.u9_tournament = u9
        self.edit.current_tournament = u11
        self.edit.current_field = u11.fields[0]

main = Main(screen,t)
fullscreen = False
while main.running:
    main.inputs,  main.SCR_SIZE, new_screen = event(main.inputs, main.SCR_SIZE)
    if main.inputs['f'] and main.inputs['ctrl']:
        if not fullscreen:
            pygame.display.quit()
            screen = pygame.display.set_mode(flags = pygame.FULLSCREEN)
            main.SCR_SIZE = screen.get_size()
            fullscreen = True
        else:
            pygame.display.quit()
            screen = pygame.display.set_mode((1000,600), flags= pygame.RESIZABLE)
            fullscreen = False
        main.already_draw = False
        #screen = pygame.display.set_mode(main.SCR_SIZE, flags= pygame.RESIZABLE|pygame.NOFRAME)
    if main.inputs["x"]and main.inputs['ctrl']:

        screen = pygame.display.set_mode(main.SCR_SIZE, flags= pygame.RESIZABLE|pygame.NOFRAME)
    if new_screen and not fullscreen:
        #main.SCR_SIZE = [main.SCR_SIZE[0]//5*5, main.SCR_SIZE[1]//5*5]
        screen = pygame.display.set_mode(main.SCR_SIZE, flags= pygame.RESIZABLE)
        main.already_draw = False

    main._step_(screen)
    pygame.display.flip()
    clock.tick(clock_speed)

pygame.quit()


