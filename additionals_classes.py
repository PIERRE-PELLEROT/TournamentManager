# Créé par PIERRE.PELLEROT, le 21/12/2023 en Python 3.7
from methode import button, rect, YELLOW, RED, click_in, WHITE, BLUE, GREY
import methode
from random import randint
from saves import save, save_u9
from sounds import SoundManager

class Create:
    def __init__(self, main, team):
        self.page = 'team'
        self.team = team
        self.main = main
        self.writting_team_id = None
        self.writting_team = False
        self.writting_nb_group = False
        self.nb_group = 4
        self.choosing_team = None
        self.choosing_place = None
        self.nb_field = 2
        self.name_tournament = 'U11'
        self.time_game= 10
        self.writting_time_game = False
        self.time_btw_game= 2
        self.writting_time_btw_game = False
        self.writting_nb_field = False
        self.writting_name = False
        self.name_fields = [str(i) for i in range(1, self.nb_field+1)]
        self.first_time = [8, 30]
        self.second_time = [13, 30]
        self.writting_first_time = False
        self.writting_first_time_id = None
        self.writting_second_time = False
        self.writting_field_name = False
    def _step_(self, screen):
        self._draw_(screen)
        if self.page == 'team':
            if self.writting_nb_group:
                if self.main.inputs['enter']:
                    self.writting_nb_group = False
                    self.nb_group= int(self.nb_group)
                elif self.main.inputs['backspace'] and len(self.nb_group)>0:
                    self.nb_group = self.nb_group[:-1]
                elif self.main.inputs['touche_presse'].isalnum() :
                    self.nb_group += self.main.inputs['touche_presse']
            elif self.writting_team:
                name = self.team[self.writting_team_id].name
                if self.main.inputs['enter']:
                    try:
                        self.writting_team = False
                        self.writting_team_id = None
                    except: pass
                elif self.main.inputs['backspace'] and len(name)>0:
                    self.team[self.writting_team_id].name = self.team[self.writting_team_id].name[:-1]
                elif self.main.inputs['touche_presse'].isalnum() :
                    self.team[self.writting_team_id].name += self.main.inputs['touche_presse']
                elif self.main.inputs['touche_presse']=="-" or self.main.inputs['space']:
                    self.team[self.writting_team_id].name +=" "
            else:
                for i in range(len(self.btn_team)):
                    if click_in(self.main.inputs['click_gauche'], self.btn_team[i]):
                        self.writting_team_id = i
                        self.writting_team = True
                if click_in(self.main.inputs['click_gauche'], self.btn_nb_group):
                        self.writting_nb_group = True
                        self.nb_group= str(self.nb_group)
                elif click_in(self.main.inputs['click_gauche'], self.btn_add_team):
                    self.team.append(Team('Nom'))
                elif click_in(self.main.inputs['click_gauche'], self.btn_rmv_team):
                    self.team.pop()
                elif click_in(self.main.inputs['click_gauche'], self.btn_validate):
                    self.page = 'groups'
                    num_by_group= len(self.team)/self.nb_group
                    if num_by_group%1 != 0:
                        num_min = len(self.team)//self.nb_group
                        group = [None]*num_min
                        self.groups = [group.copy() for i in range(self.nb_group)]
                        for i in range(len(self.team)-self.nb_group*num_min):
                            self.groups[i].append(None)
                    else:
                        num_by_group = int(len(self.team)/self.nb_group)
                        group = [None]*num_by_group
                        self.groups = [group.copy() for i in range(self.nb_group)]
                    self.team_placed = []

        elif self.page == 'groups':
            for i in range(len(self.btn_team)):
                if click_in(self.main.inputs['click_gauche'], self.btn_team[i]):
                    self.choosing_team = i
                    if self.choosing_place != None:
                        if self.team[self.choosing_team] in self.team_placed:
                                for i in range(len(self.groups)):
                                    try:
                                        self.groups[i].remove(self.team[self.choosing_team])
                                    except: pass
                                if self.team[self.choosing_team] in self.team_placed:
                                    raise ValueError(self.team[self.choosing_team])
                        if self.groups[self.choosing_place[0]][self.choosing_place[1]] != None:
                                self.team_placed.remove( self.groups[self.choosing_place[0]][self.choosing_place[1]])
                        self.groups[self.choosing_place[0]][self.choosing_place[1]] = self.team[self.choosing_team]
                        self.team_placed.append( self.team[self.choosing_team])
                        self.choosing_place = None
                        self.choosing_team = None

            for i in range(len(self.btn_place_group)):
                for j in range(len(self.btn_place_group[i])):
                    if click_in(self.main.inputs['click_gauche'], self.btn_place_group[i][j]):
                        self.choosing_place = [i,j]
                        if self.choosing_team != None:
                            if self.team[self.choosing_team] in self.team_placed:
                                for i in range(len(self.groups)):
                                    try:
                                        self.groups[i].remove(self.team[self.choosing_team])
                                        self.groups[i].append(None)
                                        self.team_placed.remove(self.team[self.choosing_team])
                                    except: pass
                                if self.team[self.choosing_team] in self.team_placed:
                                    raise ValueError(self.team[self.choosing_team], self.groups)
                            if self.groups[self.choosing_place[0]][self.choosing_place[1]] != None:
                                self.team_placed.remove( self.groups[self.choosing_place[0]][self.choosing_place[1]])
                            self.groups[self.choosing_place[0]][self.choosing_place[1]] = self.team[self.choosing_team]
                            self.team_placed.append( self.team[self.choosing_team])
                            self.choosing_place = None
                            self.choosing_team = None
            if click_in(self.main.inputs['click_gauche'], self.btn_validate):
                self.create_groups()
            if click_in(self.main.inputs['click_gauche'], self.btn_auto_fill):
                self.groups = create_groups(self.team, self.groups,int(len(self.team)/self.nb_group))
                self.create_groups()
        elif self.page == 'params':
            if self.writting_time_game:
                if self.main.inputs['enter']:
                    self.writting_time_game = False
                    self.time_game = int(self.time_game)
                elif self.main.inputs['backspace'] and len(self.time_game)>0:
                    self.time_game = self.time_game[:-1]
                elif self.main.inputs['touche_presse'].isnumeric() :
                    self.time_game += self.main.inputs['touche_presse']
            elif self.writting_time_btw_game:
                if self.main.inputs['enter']:
                    self.writting_time_btw_game = False
                    self.time_btw_game = int(self.time_btw_game)
                elif self.main.inputs['backspace'] and len(self.time_btw_game)>0:
                    self.time_btw_game = self.time_btw_game[:-1]
                elif self.main.inputs['touche_presse'].isnumeric() :
                    self.time_btw_game += self.main.inputs['touche_presse']
            elif self.writting_nb_field:
                if self.main.inputs['enter']:
                    self.writting_nb_field = False
                    self.nb_field = int(self.nb_field)
                    self.name_fields = [str(i) for i in range(1, self.nb_field+1)]
                elif self.main.inputs['backspace'] and len(self.nb_field)>0:
                    self.nb_field = self.nb_field[:-1]
                elif self.main.inputs['touche_presse'].isnumeric() :
                    self.nb_field += self.main.inputs['touche_presse']
            elif self.writting_name:
                if self.main.inputs['enter']:
                    self.writting_name = False
                elif self.main.inputs['backspace'] and len(self.name_tournament)>0:
                    self.name_tournament = self.name_tournament[:-1]
                elif self.main.inputs['touche_presse'].isalnum() :
                    self.name_tournament += self.main.inputs['touche_presse']
            elif self.writting_first_time:
                if self.main.inputs['enter']:
                    self.writting_first_time = False
                    self.first_time[self.writting_first_time_id] = int(self.first_time[self.writting_first_time_id])
                    if self.first_time[self.writting_first_time_id] > 60:
                        self.writting_first_time = True
                        self.first_time[self.writting_first_time_id] =""
                elif self.main.inputs['backspace'] and len(self.first_time[self.writting_first_time_id])>0:
                    self.first_time[self.writting_first_time_id] = self.first_time[self.writting_first_time_id][:-1]
                elif self.main.inputs['touche_presse'].isnumeric() :
                    self.first_time[self.writting_first_time_id] += self.main.inputs['touche_presse']
            elif self.writting_second_time:
                if self.main.inputs['enter']:
                    self.writting_second_time = False
                    self.second_time[self.writting_second_time_id] = int(self.second_time[self.writting_second_time_id])
                elif self.main.inputs['backspace'] and len(self.second_time[self.writting_second_time_id])>0:
                    self.second_time[self.writting_second_time_id] = self.second_time[self.writting_second_time_id][:-1]
                elif self.main.inputs['touche_presse'].isnumeric() :
                    self.second_time[self.writting_second_time_id] += self.main.inputs['touche_presse']
            elif self.writting_field_name:
                if self.main.inputs['enter']:
                    self.writting_field_name = False
                elif self.main.inputs['backspace'] and len(self.name_fields[self.writting_field_name_id])>0:
                    self.name_fields[self.writting_field_name_id] = self.name_fields[self.writting_field_name_id][:-1]
                elif self.main.inputs['touche_presse'].isalnum() :
                    self.name_fields[self.writting_field_name_id] += self.main.inputs['touche_presse']

            else:
                if click_in(self.main.inputs['click_gauche'], self.btn_validate):
                    self.create_tournament()
                elif click_in(self.main.inputs['click_gauche'], self.btn_time_game):
                    self.writting_time_game = True
                    self.time_game = str(self.time_game)
                elif click_in(self.main.inputs['click_gauche'], self.btn_time_btw_game):
                    self.writting_time_btw_game = True
                    self.time_btw_game = str(self.time_btw_game)
                elif click_in(self.main.inputs['click_gauche'], self.btn_nb_field):
                    self.writting_nb_field = True
                    self.nb_field = str(self.nb_field)

                elif click_in(self.main.inputs['click_gauche'], self.btn_name):
                    self.writting_name = True

                elif click_in(self.main.inputs['click_gauche'], self.btn_first_time[0]):
                    self.writting_first_time = True
                    self.writting_first_time_id = 0
                    self.first_time[0] = str(self.first_time[0])
                elif click_in(self.main.inputs['click_gauche'], self.btn_first_time[1]):
                    self.writting_first_time = True
                    self.writting_first_time_id = 1
                    self.first_time[1] = str(self.first_time[1])
                elif click_in(self.main.inputs['click_gauche'], self.btn_second_time[0]):
                    self.writting_second_time = True
                    self.writting_second_time_id = 0
                    self.second_time[0] = str(self.second_time[0])
                elif click_in(self.main.inputs['click_gauche'], self.btn_second_time[1]):
                    self.writting_second_time = True
                    self.writting_second_time_id = 1
                    self.second_time[1] = str(self.second_time[1])
                else :
                    for i in range(len(self.btn_name_fields)):
                        if click_in(self.main.inputs['click_gauche'], self.btn_name_fields[i]):
                            self.writting_field_name = True
                            self.writting_field_name_id = i


    def _draw_(self, screen):
        if self.page == 'team':
            screen.fill(YELLOW)
            self.btn_team= []
            dim = [0, 0, self.main.SCR_SIZE[0]//4, self.main.SCR_SIZE[1]//(len(self.team)+1)]
            button(screen, 'Equipes:'+str(len(self.team)), dim, border = 1)
            dim[1]+= dim[3]
            for  i in range(len(self.team)):
                if self.writting_team_id == i:
                    color = BLUE
                else:
                    color = WHITE
                self.btn_team.append(
                button(screen, self.team[i], dim, color, border = 1)
                )
                dim[1]+= dim[3]

            dim = [self.main.SCR_SIZE[0]//2-self.main.SCR_SIZE[0]//5, 0, self.main.SCR_SIZE[0]//5, self.main.SCR_SIZE[1]//10]
            self.btn_add_team = button(screen, 'Nouv Equipe', dim, border =1)
            dim[1]+= dim[3]
            self.btn_rmv_team = button(screen, 'Supp Equipe', dim, border =1)


            dim = [self.main.SCR_SIZE[0]//2, 0, self.main.SCR_SIZE[0]//5, self.main.SCR_SIZE[1]//10]
            button(screen, 'Nombre de Groupes', dim, border = 1)
            dim[1]+= dim[3]
            if self.writting_nb_group:
                color= BLUE

            else:
                color = WHITE
            self.btn_nb_group = button(screen, self.nb_group, dim, color, border=1)
            dim = [self.main.SCR_SIZE[0]//2, self.main.SCR_SIZE[1]//10 *9, self.main.SCR_SIZE[0]//5, self.main.SCR_SIZE[1]//10]
            self.btn_validate = button(screen, 'Valider', dim, border = 1)

        elif self.page == 'groups':
            screen.fill(YELLOW)
            self.btn_team= []
            dim = [0, 0, self.main.SCR_SIZE[0]//4, self.main.SCR_SIZE[1]//(len(self.team)+1)]
            button(screen, 'Equipes', dim, border = 1)
            dim[1]+= dim[3]
            for  i in range(len(self.team)):
                if self.choosing_team == i:
                    color = BLUE
                elif self.team[i] in self.team_placed:
                    color = GREY
                else:
                    color = WHITE
                self.btn_team.append(
                button(screen, self.team[i], dim, color, border = 1)
                )
                dim[1]+= dim[3]

            width = (self.main.SCR_SIZE[0]//2) // self.nb_group
            dim=[self.main.SCR_SIZE[0]//2, 0, width, self.main.SCR_SIZE[1]//10]
            self.btn_place_group = []
            name_groups = ['A', 'B', 'C', 'D', 'E', 'F']
            for i in range(len(self.groups)):
                button(screen, name_groups[i], dim, border = 1)
                self.btn_place_group.append([])

                for j in range(len(self.groups[i])):
                    dim[1]+= dim[3]
                    if self.choosing_place == [i,j]:
                        color = BLUE
                    else:
                        color = WHITE
                    self.btn_place_group[i].append(
                    button(screen, self.groups[i][j], dim, color, border = 1)
                    )
                dim[0]+=dim[2]
                dim[1]= 0
            dim = [self.main.SCR_SIZE[0]//2, self.main.SCR_SIZE[1]//10 *9, self.main.SCR_SIZE[0]//5, self.main.SCR_SIZE[1]//10]
            self.btn_validate = button(screen, 'Valider', dim, border = 1)
            dim[0]+=dim[2]
            self.btn_auto_fill = button(screen, 'AUTO', dim, border = 1)

        elif self.page=='params':
            screen.fill(YELLOW)
            dim=[0,0,128,64]
            button(screen, 'Premier Match Matin', dim, border =1)
            dim[2]/=2
            dim[1]+=dim[3]
            color = WHITE
            if self.writting_first_time and self.writting_first_time_id == 0:
                color = BLUE
            self.btn_first_time = [button(screen, self.first_time[0], dim, color, border =1)]
            dim[0]+=dim[2]
            color = WHITE
            if self.writting_first_time and self.writting_first_time_id == 1:
                color = BLUE
            self.btn_first_time.append(button(screen, self.first_time[1], dim, color, border =1))
            dim=[128,0,128,64]
            button(screen, 'Premier Match Après-midi', dim, border =1)
            dim[2]/=2
            dim[1]+=dim[3]
            color = WHITE
            if self.writting_second_time and self.writting_second_time_id == 0:
                color = BLUE
            self.btn_second_time = [button(screen, self.second_time[0], dim, color, border =1)]
            dim[0]+=dim[2]
            color = WHITE
            if self.writting_second_time and self.writting_second_time_id == 1:
                color = BLUE
            self.btn_second_time.append(button(screen, self.second_time[1], dim, color, border =1))

            dim=[0,128,128,64]
            button(screen, "Temps de jeu", dim, border =1)
            dim[1]+=dim[3]
            if self.writting_time_game:
                color = BLUE
            else:
                color = WHITE
            self.btn_time_game = button(screen, self.time_game, dim, color, border =1)
            dim[0]+=dim[2]
            dim[1]-=dim[3]
            if self.writting_time_btw_game:
                color = BLUE
            else:
                color = WHITE
            button(screen, "Temps entre les matchs", dim, border =1)
            dim[1]+=dim[3]
            self.btn_time_btw_game = button(screen, self.time_btw_game, dim, color, border =1)

            dim=[0,256,512,64]
            button(screen, 'Nombre de Terrains', dim)
            dim[1]+=dim[3]
            if self.writting_nb_field:
                color = BLUE
            else:
                color = WHITE
            self.btn_nb_field = button(screen, self.nb_field, dim, color, border = 1)
            dim[1]+=dim[3]
            if not self.writting_nb_field:
                dim[2]/=self.nb_field
                self.btn_name_fields = []
                for i in range(self.nb_field):
                    color = WHITE
                    if self.writting_field_name and self.writting_field_name_id == i:
                        color = BLUE
                    self.btn_name_fields.append( button(screen, self.name_fields[i], dim, color, border=1))
                    dim[0]+=dim[2]

            dim=[500,0,128,64]
            button(screen, 'Nom du tournoi', dim)
            dim[1]+=dim[3]
            if self.writting_name:
                color = BLUE
            else:
                color= WHITE
            self.btn_name = button(screen, self.name_tournament, dim,color, border = 1)

            dim = [self.main.SCR_SIZE[0]//2, self.main.SCR_SIZE[1]//10 *9, self.main.SCR_SIZE[0]//5, self.main.SCR_SIZE[1]//10]
            self.btn_validate = button(screen, 'Valider', dim, border = 1)


    def create_groups(self):
        team_in_group = []
        for i in range(len(self.groups)):
            for j in range(len(self.groups[i])):
                if type(self.groups[i][j])!=Team:
                    raise ValueError(self.groups[i][j], i,j)
                elif self.groups[i][j] in team_in_group:
                    raise ValueError(self.groups[i][j], team_in_group)
                else:
                    team_in_group.append(self.groups[i][j])

        name_groups = ['A', 'B', 'C', 'D', 'E', 'F']
        for i in range(len(self.groups)):
            self.groups[i] = Groups(name_groups[i], self.groups[i])
        self.page = 'params'

    def create_tournament(self):
        fields = []
        hour_games = [Hour(self.first_time[0], self.first_time[1]),
                    Hour(self.second_time[0], self.second_time[1])]
        time_rotation = [self.time_game, self.time_btw_game]
        for i in range(self.nb_field):
            fields.append(Field(self.name_fields[i], hour_games[1], time_rotation))

        if self.name_tournament == 'U11':
            u11 = Tournament(self.name_tournament, self.groups, fields, hour_games, time_rotation)
            self.main.u11_tournament = u11
            self.main.u11_tournament.create_calendar(1,2,3)
            print(self.main.u11_tournament.create_final_stage('1/4'))
            save(self.main.u11_tournament)
            print(self.main.u11_tournament.groups[0].teams, self.main.u11_tournament == u11)
        elif self.name_tournament == 'U9':
            u9 = Tournament(self.name_tournament, self.groups, fields, hour_games, time_rotation)
            self.main.u9_tournament = u9
            self.main.u9_tournament.create_calendar(1,2,3)

            save_u9(self.main.u9_tournament)
        self.main.type_screen = 'EDIT'
        self.main.load_tournaments()
        self.main.edit.current_tournament = self.main.u11_tournament
        self.main.edit.current_field = u11.fields[0]
        self.main.edit.u11_tournament = self.main.u11_tournament
        self.main.edit.current_field = u11.fields[0]
        del self.main.create

class Team:
    def __init__(self, name):
        self.name = name
        self.match_played = 0
        self.points = 0
        self.goal_for = 0
        self.goal_against = 0
        self.goal_diff = 0


    def __repr__(self):
        return self.name

    def get_calendar(self,calendar):
        self.calendar= []
        for i in range(len(calendar)):
            if calendar[i].team1 == self or calendar[i].team2 == self:
                self.calendar.append(calendar[i])


class Hour:
    def __init__(self, hour:int, minute:int):
        self.hour = hour
        self.minute = minute
    def __sub__(self, other):
        return (self.hour - other.hour) * 60 + self.minute - other.minute
    def __lt__(self, other):
        if self.hour < other.hour:
            return True
        elif self.hour > other.hour:
            return False
        elif self.minute < other.minute:
            return True
        else:
            return False
    def __gt__(self, other):
        if self.hour == other.hour and self.minute == other.minute:
            return False
        return not self < other
    def __repr__(self):
        if self.hour < 10 and self.minute<10:
            return "0" + str(self.hour) + ":" + "0" + str(self.minute)
        elif self.minute<10:
            return str(self.hour) + ":" + "0" + str(self.minute)
        elif self.hour<10:
            return "0" + str(self.hour) + ":" + str(self.minute)
        return str(self.hour) + ":" + str(self.minute)

    def add_minutes(self, minutes, create_new_hour = False):
        if not create_new_hour:
            while minutes >= 60:
                self.hour+=1
                minutes -= 60
            self.minute += minutes
            if self.minute >= 60:
                self.minute -= 60
                self.hour += 1
            if self.hour >= 24:
                self.hour -= 24
            if self.minute < 0:
                self.hour -=1
                self.minute += 60

        else:
            new_hour = Hour(self.hour, self.minute)
            new_hour.add_minutes(minutes)
            return new_hour


class Groups:
    def __init__(self, name, teams):
        self.teams = teams
        self.name = name

        for i in range(len(self.teams)):
            self.teams[i].group = str(self)

        self.ranking = self.teams.copy()
    def __repr__(self):
        return 'GROUPE '+self.name
    def update_ranking(self):
        def sort_by_goal_for(team):
            return team.goal_for
        def sort_by_goal_diff(team):
            return team.goal_diff
        def sort_by_points(team):
            return team.points

        self.ranking = sorted(self.ranking, key= sort_by_goal_for, reverse = True)
        self.ranking = sorted(self.ranking, key= sort_by_goal_diff, reverse = True)
        self.ranking = sorted(self.ranking, key= sort_by_points, reverse = True)

    def draw_ranking(self, screen, pos, size, team_by_group= None):
        size[0] = size[0]//6 * 6
        if team_by_group == None:
            height = size[1]//(len(self.teams)+2)
            size[1] = height*(len(self.teams)+2)
        else:
            height = size[1]//(team_by_group+2)
            size[1] = height*(team_by_group+2)
        rect(screen, pos, size, GREY, border = 1)
        button(screen, self, [pos[0], pos[1], size[0], height], RED, color2 = YELLOW,#(100,100,255),
                    border = 1, font='couriernew', gradation = True)
        pos[1]+=height

        #set the size of the text
        id_max = None
        max = 0
        for i in range(len(self.teams)):
            if len(str(self.teams[i])) > max:
                max = len(str(self.teams[i]))
                id_max = i
        size_text = methode.button_gst(screen, self.teams[id_max], (pos[0], pos[1]+height*i,size[0]//2,height), border = 1)

        button(screen,'Equipe', (pos[0], pos[1],size[0]//2,height),border = 1,size_text = size_text)
        button( screen,'Pts',
                (pos[0]+size[0]//2, pos[1],size[0]//6,height),
                border = 1,size_text = size_text)
        button( screen,'DB',
                (pos[0]+size[0]//2+size[0]//6, pos[1],size[0]//6,height),
                border = 1,size_text = size_text)
        button( screen,'BP',
                (pos[0]+size[0]//2+size[0]//3, pos[1],size[0]//6,height),
                border = 1,size_text = size_text)
        pos[1]+=height


        for i in range(len(self.teams)):
            button(screen,self.ranking[i],
                    (pos[0], pos[1]+height*i,size[0]//2,height),
                    border = 1,size_text = size_text)
            button( screen,self.ranking[i].points,
                    (pos[0]+size[0]//2, pos[1]+height*i,size[0]//6,height),
                    border = 1,size_text = size_text)
            button( screen,self.ranking[i].goal_diff,
                    (pos[0]+size[0]//2+size[0]//6, pos[1]+height*i,size[0]//6,height),
                    border = 1,size_text = size_text)
            button( screen,self.ranking[i].goal_for,
                    (pos[0]+size[0]//2+size[0]//3, pos[1]+height*i,size[0]//6,height),
                    border = 1,size_text = size_text)

    def create_calendar(self, first_game:Hour, time_game, time_btw_game, rotation, fields_available):
        """rotation = numbers of groups"""
        if len(self.teams) == 4:
            second_game = first_game.add_minutes((time_game+time_btw_game)*rotation, True)
            third_game = second_game.add_minutes((time_game+time_btw_game)*rotation, True)
            self.calendar=[
        Match([ self.teams[0] , self.teams[1] ], first_game , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[3] ], first_game , fields_available[1].name, str(self)),
        Match([ self.teams[0] , self.teams[2] ], second_game ,  fields_available[0].name, str(self)),
        Match([ self.teams[1] , self.teams[3] ], second_game ,  fields_available[1].name, str(self)),
        Match([ self.teams[0] , self.teams[3] ], third_game ,  fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[1] ], third_game ,  fields_available[1].name, str(self)),
                             ]
        elif len(self.teams) == 6:
            hour_games = [first_game]
            for i in range(1,8):
                hour_games.append(hour_games[i-1].add_minutes((time_game+time_btw_game)*rotation, True))
            self.calendar=[
        Match([ self.teams[0] , self.teams[1] ], hour_games[0] , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[3] ], hour_games[0] , fields_available[1].name, str(self)),
        Match([ self.teams[4] , self.teams[5] ], hour_games[1] , fields_available[0].name, str(self)),

        Match([ self.teams[0] , self.teams[2] ], hour_games[1] , fields_available[1].name, str(self)),
        Match([ self.teams[1] , self.teams[5] ], hour_games[2] , fields_available[0].name, str(self)),
        Match([ self.teams[3] , self.teams[4] ], hour_games[2] , fields_available[1].name, str(self)),

        Match([ self.teams[0] , self.teams[3] ], hour_games[3] , fields_available[1].name, str(self)),
        Match([ self.teams[1] , self.teams[4] ], hour_games[3] , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[5] ], hour_games[4] , fields_available[1].name, str(self)),

        Match([ self.teams[0] , self.teams[4] ], hour_games[4] , fields_available[0].name, str(self)),
        Match([ self.teams[1] , self.teams[2] ], hour_games[5] , fields_available[1].name, str(self)),
        Match([ self.teams[3] , self.teams[5] ], hour_games[5] , fields_available[0].name, str(self)),

        Match([ self.teams[0] , self.teams[5] ], hour_games[6] , fields_available[1].name, str(self)),
        Match([ self.teams[3] , self.teams[1] ], hour_games[6] , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[4] ], hour_games[7] , fields_available[1].name, str(self)),
                             ]
        elif len(self.teams) == 5:
            hour_games = [first_game]
            for i in range(1,5):
                hour_games.append(hour_games[i-1].add_minutes((time_game+time_btw_game)*rotation, True))
            self.calendar=[
        Match([ self.teams[0] , self.teams[1] ], hour_games[0] , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[3] ], hour_games[0] , fields_available[1].name, str(self)),

        Match([ self.teams[0] , self.teams[2] ], hour_games[1] , fields_available[1].name, str(self)),
        Match([ self.teams[3] , self.teams[4] ], hour_games[1] , fields_available[0].name, str(self)),

        Match([ self.teams[1] , self.teams[3] ], hour_games[2] , fields_available[0].name, str(self)),
        Match([ self.teams[2] , self.teams[4] ], hour_games[2] , fields_available[1].name, str(self)),

        Match([ self.teams[0] , self.teams[4] ], hour_games[3] , fields_available[0].name, str(self)),
        Match([ self.teams[1] , self.teams[2] ], hour_games[3] , fields_available[1].name, str(self)),

        Match([ self.teams[0] , self.teams[3] ], hour_games[4] , fields_available[1].name, str(self)),
        Match([ self.teams[4] , self.teams[1] ], hour_games[4] , fields_available[0].name, str(self)),
                             ]
        elif len(self.teams) == 3:
            hour_games = [first_game]
            for i in range(1,3):
                hour_games.append(hour_games[i-1].add_minutes((time_game+time_btw_game)*rotation, True))
            self.calendar=[
            Match([ self.teams[0] , self.teams[1] ], hour_games[0] , fields_available[0].name, str(self)),
            Match([ self.teams[0] , self.teams[2] ], hour_games[1] , fields_available[0].name, str(self)),
            Match([ self.teams[2] , self.teams[1] ], hour_games[2] , fields_available[0].name, str(self)),
            ]

    @property
    def first(self):
        finish = True
        for i in range(len(self.calendar)):
            if not self.calendar[i].is_played:
                finish = False
        if finish:
            return self.ranking[0]
        else:
            return '1er '+ str(self)
    @property
    def second(self):
        finish = True
        for i in range(len(self.calendar)):
            if not self.calendar[i].is_played:
                finish = False
        if finish:
            return self.ranking[1]
        else:
            return '2ème '+ str(self)
    @property
    def third(self):
        finish = True
        for i in range(len(self.calendar)):
            if not self.calendar[i].is_played:
                finish = False
        if finish:
            return self.ranking[2]
        else:
            return '3ème '+ str(self)
    @property
    def fourth(self):
        finish = True
        for i in range(len(self.calendar)):
            if not self.calendar[i].is_played:
                finish = False
        if finish:
            try:return self.ranking[3]
            except: return 'EXEMPT'
        else:
            return '4ème '+ str(self)

class Tournament:

    def __init__(self, name:str, groups:list, fields:list = None, hour_game:list = None, time_rotation = None, first_round:str = '1/4'):
        self.groups = groups
        self.name = name
        if hour_game!= None:
            self.hour_game = hour_game
        else:
            self.hour_game = [Hour(10,0), Hour(14,0)]
        if time_rotation != None:
            self.time_rotation = time_rotation
        else:
            self.time_rotation = [10,2]
        if fields == None:
            if name == 'U11':
                self.fields = [Field('A', self.hour_game[1], self.time_rotation),
                 Field('B', self.hour_game[1], self.time_rotation)]
            else:
                self.fields = [Field('1',self.hour_game[1], self.time_rotation),
                Field('2',self.hour_game[1], self.time_rotation),
                Field('3',self.hour_game[1], self.time_rotation),
                Field('4',self.hour_game[1], self.time_rotation)]
        else:
            self.fields = fields



        self.first_round = '1/4'
        self.round = 0
        self.groups_ended = False
        self.goals= 0
        self.displaying = 'morning'
        self.display = 'ranking'
    def __repr__(self):
        return self.name

    def create_calendar(self, first_game:Hour, time_game:int, time_btw_game:int):

        first_game = self.hour_game[0]
        time_game, time_btw_game = self.time_rotation
        num_groups = len(self.groups)
        self.calendar = []
        num_fields = len(self.fields)
        if num_fields == 4:
            fields_available = [self.fields[0:2], self.fields[2:]]
            id_field = 0
        else:
            fields_available = self.fields
        group_by_time = num_fields//2

        for i in range(num_groups):
            time =first_game.add_minutes((time_btw_game+time_game)*(i//group_by_time), True)

            if num_fields == 4:
                self.groups[i].create_calendar( time, time_game,
                                                time_btw_game, num_groups//2,
                                                fields_available[id_field])
                id_field += 1
                if id_field == 2:
                    id_field = 0
            else:
                if len(self.groups[i].teams) == 3:
                    self.groups[i].create_calendar( time, time_game,
                                                time_btw_game, num_groups,
                                                [fields_available[i%2]])
                else:
                    self.groups[i].create_calendar( time, time_game,
                                                time_btw_game, num_groups,
                                                fields_available)

            self.calendar += self.groups[i].calendar





        self.calendar.sort(key = sort_calendar_by_minute)
        self.calendar.sort(key = sort_calendar_by_hour)

        for i in range(len(self.groups)):
            for j in range(len(self.groups[i].teams)):
                self.groups[i].teams[j].get_calendar(self.calendar)

        for i in range(len(self.fields)):
            self.fields[i].get_calendar(self.calendar)

    def create_final_stage(self, first_round, update=False):
        field_avalaible = self.fields
        first_game:Hour=self.hour_game[1]
        time_game = self.time_rotation[0]
        time_btw_game= self.time_rotation[1]

        if first_round == '1/4':
            second_game = first_game.add_minutes(time_game+time_btw_game, True)
            third_game = second_game.add_minutes(time_game+time_btw_game, True)
            fourth_game = third_game.add_minutes(time_game+time_btw_game, True)
            if len(self.groups)== 4:
                self.matches = [
    [
    Match([self.groups[0].third, self.groups[1].fourth],first_game, field_avalaible[0].name, '8-16(1)', type='round' ),
    Match([self.groups[2].third, self.groups[3].fourth],second_game, field_avalaible[0].name, '8-16(2)', type='round' ),
    Match([self.groups[1].third, self.groups[0].fourth],first_game, field_avalaible[1].name, '8-16(3)', type='round' ),
    Match([self.groups[3].third, self.groups[2].fourth],second_game, field_avalaible[1].name, '8-16(4)', type='round' ),
                ],
                [
    Match([self.groups[0].first, self.groups[1].second],third_game, field_avalaible[0].name, '1/4(1)', type='round' ),
    Match([self.groups[1].first, self.groups[0].second],third_game, field_avalaible[1].name, '1/4(2)', type='round' ),
    Match([self.groups[2].first, self.groups[3].second],fourth_game, field_avalaible[0].name, '1/4(3)', type='round' ),
    Match([self.groups[3].first, self.groups[2].second],fourth_game, field_avalaible[1].name, '1/4(4)', type='round' ),
                ]

                ]
                first_game = fourth_game.add_minutes(time_game+time_btw_game, True)
                second_game = first_game.add_minutes(time_game+time_btw_game, True)
                third_game = second_game.add_minutes(time_game+time_btw_game, True)
                fourth_game = third_game.add_minutes(time_game+time_btw_game, True)

                self.matches.append(
    [Match([self.matches[0][0].looser, self.matches[0][1].looser], first_game,field_avalaible[0].name, '12-16(1)', type='round' ),
    Match([self.matches[0][2].looser, self.matches[0][3].looser], first_game,field_avalaible[1].name, '12-16(2)', type='round' ),
    Match([self.matches[0][0].winner, self.matches[0][1].winner], second_game,field_avalaible[0].name, '8-12(1)', type='round' ),
    Match([self.matches[0][2].winner, self.matches[0][3].winner], second_game,field_avalaible[1].name, '8-12(2)', type='round' ),
                ]
                )
                self.matches.append([
                Match([self.matches[1][0].looser, self.matches[1][1].looser], third_game,field_avalaible[0].name, '4-8(1)', type='round' ),
    Match([self.matches[1][2].looser, self.matches[1][3].looser], third_game,field_avalaible[1].name, '4-8(2)', type='round' ),
    Match([self.matches[1][0].winner, self.matches[1][1].winner], fourth_game,field_avalaible[0].name, '1/2(1)', type='round' ),
    Match([self.matches[1][2].winner, self.matches[1][3].winner], fourth_game,field_avalaible[1].name, '1/2(2)', type='round' ),
                ]
                )
                first_game = fourth_game.add_minutes(time_game+time_btw_game, True)
                second_game = first_game.add_minutes(time_game+time_btw_game, True)
                third_game = second_game.add_minutes(time_game+time_btw_game, True)
                fourth_game = third_game.add_minutes(time_game+time_btw_game, True)
                final_game = fourth_game.add_minutes(time_game+time_btw_game, True)

                self.matches.append(
    [Match([self.matches[2][0].looser, self.matches[2][1].looser], first_game,field_avalaible[0].name, '15-16', type='round' ),
    Match([self.matches[2][2].looser, self.matches[2][3].looser], first_game,field_avalaible[1].name, '11-12', type='round' ),
    Match([self.matches[2][0].winner, self.matches[2][1].winner], second_game,field_avalaible[0].name, '13-14', type='round' ),
    Match([self.matches[2][2].winner, self.matches[2][3].winner], second_game,field_avalaible[1].name, '9-10', type='round' ),
                ])
                self.matches.append(
    [Match([self.matches[3][0].looser, self.matches[3][1].looser], third_game,field_avalaible[0].name, '7-8', type='round' ),
    Match([self.matches[3][2].looser, self.matches[3][3].looser], fourth_game,field_avalaible[0].name,  '3-4', type='round' ),
    Match([self.matches[3][0].winner, self.matches[3][1].winner], third_game,field_avalaible[1].name, '5-6', type='round' ),
    Match([self.matches[3][2].winner, self.matches[3][3].winner], final_game,field_avalaible[0].name, 'Finale', type='round' ),
                ])

                if update:
                    for i in range(len(self.calendar)):
                        if self.calendar[i].hour == self.hour_game[1]:
                            x= i
                            break
                        elif not self.calendar[i].is_played:
                            return False

                    self.calendar[x:] = self.matches[0] + self.matches[1] + self.matches[2]+self.matches[3]+ self.matches[4]+self.matches[5]
                else:
                    self.calendar += self.matches[0] + self.matches[1] + self.matches[2]+self.matches[3]+ self.matches[4]+self.matches[5]
                for i in range(len(self.fields)):
                    self.fields[i].get_calendar(self.calendar)

        self.calendar.sort(key = sort_calendar_by_minute)
        self.calendar.sort(key = sort_calendar_by_hour)
        self.round += 1
        return True


    def _draw_final_stage_(self, screen, pos, size):
        rect(screen, pos, size, YELLOW, 1)
        if self.first_round == '1/4':
            width = int(size[0]/30)
            height = int(size[1]/10)
            size_text_team = 35
            def draw_game(game, pos, score_position = 'right'):
                points = [None,None,None]
                if score_position == 'right':
                    pos_round = [pos[0], pos[1], width*5, height//2]
                else:
                    pos_round = [pos[0]-width, pos[1], width*5, height//2]
                pos_team = [pos[0], pos[1], width*4, height]
                round = str(game.hour) + " TERRAIN " + str(game.field)
                button(screen, round, pos_round, border = 1)
                pos_team[1] = pos_round[1]+pos_round[3]
                button(screen, game.team1, pos_team, border = 1)
                if score_position == 'right':
                    points[0] = [pos_team[0], pos_team[1]+pos_team[3]//2]
                else:
                    points[0] = [pos_team[0]+pos_team[2], pos_team[1]+pos_team[3]//2]

                pos_score = pos_team.copy()
                if score_position == 'right':
                    pos_score[0] += pos_score[2]
                    pos_score[2]//=4
                else:
                    pos_score[2]//=4
                    pos_score[0] -= pos_score[2]

                if game.score==None:
                    score = ''
                else:
                    score =game.score_int[0]
                button(screen, score, pos_score,border = 1)
                if score_position == 'right':
                    points[2] = [pos_score[0]+pos_score[2], pos_score[1]+pos_score[3]-1]
                else:
                    points[2] = [pos_score[0], pos_score[1]+pos_score[3]-1]

                pos_team[1] += pos_team[3]
                button(screen, game.team2, pos_team, border = 1)
                if score_position == 'right':
                    points[1] = [pos_team[0], pos_team[1]+pos_team[3]//2]
                else:
                    points[1] = [pos_team[0]+pos_team[2], pos_team[1]+pos_team[3]//2]
                pos_score = pos_team.copy()
                if score_position == 'right':
                    pos_score[0] += pos_score[2]
                    pos_score[2]//=4
                else:
                    pos_score[2]//=4
                    pos_score[0] -= pos_score[2]

                if game.score==None:
                    score = ''
                else:
                    score =game.score_int[1]
                button(screen, score, pos_score,border = 1)
                return points


            points_1 = draw_game(self.matches[1][0], [pos[0]+width, pos[1]+height])
            points_2 = draw_game(self.matches[1][1], [pos[0]+width, int(pos[1]+height*6)])
            points_3 = draw_game(self.matches[1][2], [pos[0]+width*25, int(pos[1]+height)], 'left')
            points_4 = draw_game(self.matches[1][3], [pos[0]+width*25, int(pos[1]+height*6)], 'left')
            points_5 = draw_game(self.matches[3][2], [pos[0]+width*8, int(pos[1]+height*3.5)])
            points_6 = draw_game(self.matches[3][3], [pos[0]+width*18, int(pos[1]+height*3.5)], 'left')

            game = self.matches[5][3]
            pos_final = [pos[0]+width*8, pos[1]+height*7, width*5, height]
            pos_round = [pos[0]+width*12, pos[1]+height*7, width*6, height//2]
            round = str(game.hour) + "|FINALE|TERRAIN " + str(game.field)
            button(screen, round, pos_round, BLUE, text_color = RED, border =1)
            pos_team_1= pos_final.copy()
            pos_team_1[1]+=pos_round[3]
            button(screen, game.team1, pos_team_1, border=1)
            point_final=[]
            point_final.append([pos_team_1[0]+pos_team_1[2]//2, pos_team_1[1]])
            pos_score=pos_team_1.copy()
            pos_score[0]+= pos_score[2]
            pos_score[2]=width*2
            if game.score==None:
                score_1 =' '
                score_2 =' '
            else:
                score_1 =game.score_int[0]
                score_2 =game.score_int[1]
            button(screen, score_1, pos_score,border = 1)
            pos_score[0]+=pos_score[2]
            button(screen, score_2, pos_score,border = 1)
            pos_team_1[0]+= pos_score[2]*2+pos_team_1[2]
            button(screen, game.team2, pos_team_1, border=1)
            point_final.append([pos_team_1[0]+pos_team_1[2]//2, pos_team_1[1]])

            def link_points(point1,point2, color = methode.BLACK, larg = 2):
                dist_x = abs(point1[0]-point2[0])
                dist_y = abs(point1[1]-point2[1])
                if point1[0] < point2[0]:
                    if point1[1] == point2[1]:
                        methode.ligne(screen, point1, dist_x, color, larg)
                    else:
                        half_dist_x = dist_x//2
                        rest_dist_x = dist_x-half_dist_x
                        methode.ligne(screen, point1, half_dist_x, color, larg)
                        point1[0] += half_dist_x
                        if point1[1] < point2[1]:
                            methode.colonne(screen, point1, dist_y, color, larg)
                            point1[1] += dist_y
                        else:
                            dist_y += larg
                            x = [point1[0], point2[1]]
                            methode.colonne(screen, x, dist_y, color, larg)
                            point1[1] -= dist_y - larg
                            del x
                        methode.ligne(screen, point1, rest_dist_x, color, larg)
                elif point1[0] == point2[0]:
                    if point1[1] < point2[1]:
                        methode.colonne(screen, point1, dist_y, color, larg)
                    else:
                        x = [point1[0], point2[1]]
                        methode.colonne(screen, x, dist_y, color, larg)
                else:
                    link_points(point2, point1)


            link_points(points_1[2], points_5[0])
            link_points(points_2[2], points_5[1])
            link_points(points_3[2], points_6[0])
            link_points(points_4[2], points_6[1])
            link_points(points_5[2], points_6[2])
            mid_point = [pos[0]+width*15, pos[1]+height*5]
            mid_point2 = [pos[0]+width*15, pos[1]+height*6.5]
            link_points(mid_point, mid_point2)
            link_points(mid_point2, [point_final[0][0],mid_point2[1]])
            link_points([point_final[0][0],mid_point2[1]], point_final[0] )
            link_points(mid_point2, [point_final[1][0],mid_point2[1]])
            link_points([point_final[1][0],mid_point2[1]], point_final[1] )




    def update_final_stage(self):
        for i in range(len(self.calendar)):
            if not self.calendar[i].is_played:
                if type(self.calendar[i].team1) != Team:
                    x = methode.search_caractere(self.calendar[i].team1, '|')
                    if x:
                        x += 1
                        previous_game = self.calendar[i].team1[x:]
                        for j in range(i-1, 0, -1):
                            if self.calendar[j].round == previous_game:
                                if self.calendar[i].team1[:x] == 'Perdant |':
                                    self.calendar[i].team1 = self.calendar[j].looser
                                else:
                                    self.calendar[i].team1 = self.calendar[j].winner
                                break
                if type(self.calendar[i].team2) != Team:
                    try:
                        x = methode.search_caractere(self.calendar[i].team2, '|')
                    except:
                        raise ValueError(i, self.calendar[i].team2, self.calendar[i])
                    if x:
                        x += 1
                        previous_game = self.calendar[i].team2[x:]
                        for j in range(i-1, 0, -1):
                            if self.calendar[j].round == previous_game:
                                if self.calendar[i].team2[:x] == 'Perdant |':
                                    self.calendar[i].team2 = self.calendar[j].looser
                                else:
                                    self.calendar[i].team2 = self.calendar[j].winner
                                break



class Match:
    def __init__(self, teams, hour:Hour, field:str, round:str, type:str = 'groups' ):
        self.team1= teams[0]
        self.team2 = teams[1]
        self.hour = hour
        self.field = field
        if type == 'groups':
            self.group = round
        elif type == 'round':
            self.round = round
        self.score = None
        self.type = type
    def __repr__(self):
        match = str(self.team1) + " VS " + str(self.team2)
        return  match + " " + str(self.hour) + " " + self.field + " || \n"
        return  str(self.hour) + " || " + self.group

    @property
    def is_played(self):
        if self.score != None:
            return True
        else:
            return False
    @property
    def winner(self):
        if self.score!=None:
            if self.score_int[0] > self.score_int[1]:
                return self.team1
            elif self.score_int[0] < self.score_int[1]:
                return self.team2
            elif len(self.score_int)==4:
                if self.score_int[2] > self.score_int[3]:
                    return self.team1
                elif self.score_int[2] < self.score_int[3]:
                    return self.team2

        elif self.team1 == 'EXEMPT':
            return self.team2
        elif self.team2 == 'EXEMPT':
            return self.team1
        else:
            return 'Gagnant |' +self.round
    @property
    def looser(self):
        if self.score!=None:
            if self.score_int[0] < self.score_int[1]:
                return self.team1
            elif self.score_int[0] > self.score_int[1]:
                return self.team2
            elif len(self.score_int)==4:
                if self.score_int[2] > self.score_int[3]:
                    return self.team2
                elif self.score_int[2] < self.score_int[3]:
                    return self.team1
        elif self.team1 == 'EXEMPT':
            return self.team1
        elif self.team2 == 'EXEMPT':
            return self.team2
        else:
            return 'Perdant |' +self.round

class Field:
    def __init__(self, name, hour_afternoon, time_rotation):
        self.name= name
        self.hour_afternoon = hour_afternoon
        self.time_rotation = time_rotation
    def get_calendar(self, calendar:list):
        self.calendar = []
        for i in range(len(calendar)):
            if calendar[i].field == self.name:
                self.calendar.append(calendar[i])
                if len(self.calendar)>1:
                    match1 = self.calendar[-1]
                    match2 = self.calendar[-2]
                    if match1.type == match2.type:
                        try:
                            time_difference = match1.hour - match2.hour
                            time_rotation = self.time_rotation[0]+self.time_rotation[1]
                            if  time_difference> time_rotation:
                                new_time = self.calendar[-2].hour.add_minutes(time_rotation, True)
                                self.calendar.insert(-1, new_time)
                        except:
                            raise ValueError(self.calendar, self.time_rotation,i)
                    else:
                        i_match2 = calendar.index(match2)
                        i_match1 = calendar.index(match1)
                        for i in range(i_match2, i_match1):
                            if calendar[i].hour > match2.hour and  calendar[i].hour < match1.hour:
                                self.calendar.insert(-1, calendar[i].hour)


    def _draw_calendar_(self, screen, pos, size, type_of_game = 'morning', number_of_game = None):

        x = None
        for i in range(len(self.calendar)):
            hour = self.calendar[i].hour
            if hour == self.hour_afternoon:
                x=i
                break
        if type_of_game == 'afternoon':
            first_game = x
            x = len(self.calendar[x:])
        if x == None:
            x = len(self.calendar)
        if number_of_game == None:
            number_of_game = x
        print(pos)
        new_size = (size[0]//8*8, (size[1]//(number_of_game+1)) *(number_of_game+1))
        #recenter the calendar
        pos[0] += (size[0] - new_size[0])//2
        pos[1] += (size[1] - new_size[1])//2
        print(pos, size, new_size)
        size = new_size
        del new_size
        rect(screen, (pos[0]-10, pos[1]-10), (size[0]+20,size[1]+20), YELLOW, 1)
        height = size[1]//(number_of_game+1)
        dim = [pos[0], pos[1], size[0], height]
        button(screen, 'TERRAIN '+self.name, dim, RED, border = 1,font='couriernew', gradation = True, color2 = YELLOW)
        size_text = 25
        if type_of_game == 'morning':
            range_calendar = range(x)
        elif type_of_game == 'afternoon':
            range_calendar = range(first_game,len(self.calendar))
        for i in range_calendar:
            dim[1] += height
            if type(self.calendar[i]) != Match:
                dim_hour = dim.copy()
                dim_hour[2] = int(size[0]/8)
                button(screen, self.calendar[i], dim_hour, (180, 180, 180), border = 1)
                dim[0] += dim_hour[2]
                dim[2] -= dim_hour[2]
                button(screen, 'Aucun Match', dim, (180, 180, 180), border = 1)
                dim[0] -= dim_hour[2]
                dim[2] += dim_hour[2]
            elif self.calendar[i].team1 == 'EXEMPT' or self.calendar[i].team2 == 'EXEMPT':
                dim_hour = dim.copy()
                dim_hour[2] = int(size[0]/8)
                button(screen, self.calendar[i].hour, dim_hour, (180, 180, 180), border = 1)
                dim[0] += dim_hour[2]
                dim[2] -= dim_hour[2]
                button(screen, 'Aucun Match', dim, (180, 180, 180), border = 1)
                dim[0] -= dim_hour[2]
                dim[2] += dim_hour[2]
            else:
                hour = self.calendar[i].hour
                if hour == self.hour_afternoon and type_of_game == 'morning':
                    break
                dim_hour = dim.copy()
                dim_hour[2] = int(size[0]/8)
                button(screen, hour, dim_hour, border = 1,size_text = size_text)
                """dim_hour[0] += dim_hour[2]
                if type_of_game == 'morning':
                    round = self.calendar[i].group
                else:
                    round = self.calendar[i].round
                button(screen, round, dim_hour, border = 1,size_text = size_text)"""
                dim_team_1 = dim.copy()
                dim_team_1[0] += dim_hour[2]#*2
                dim_team_1[2] = int(size[0]/8*3)
                button(screen, self.calendar[i].team1, dim_team_1, border = 1, size_text = size_text)
                dim_score = dim_hour.copy()
                #dim_score[2] *= 1.5
                dim_score[0] += dim_hour[2] + dim_team_1[2]
                if  self.calendar[i].score == None:
                    txt = '-'
                else:
                    txt =  self.calendar[i].score
                button(screen, txt, dim_score, border = 1,size_text = size_text)
                dim_team_2 = dim_team_1.copy()
                dim_team_2[0] += dim_team_1[2] + dim_score[2]
                button(screen, self.calendar[i].team2, dim_team_2, border = 1,size_text = size_text)
    def get_length_calendar(self, type = 'morning'):
        x = None
        for i in range(len(self.calendar)):
            hour = self.calendar[i].hour
            if hour == self.hour_afternoon:
                x=i
                break
        if type == 'afternoon':
            return self.calendar[x:]
        return self.calendar[:x]

    def __repr__(self):
        return "TERRAIN " + self.name

class Edit:
    def __init__(self, main, tournament_u11:Tournament, tournament_u9:Tournament):
        self.main = main
        self.u11_tournament = self.main.u11_tournament
        self.u9_tournament = self.main.u9_tournament
        self.current_tournament = self.main.u11_tournament
        self.current_field = self.main.u11_tournament.fields[0]
        self.writting_score = False
        self.writting_score_id = None
        self.part = 0
        self.hour_selected = None
    def _step_(self, screen):
        self._draw_(screen)


        if self.writting_score:
            self.write_score()

        else:
            if self.main.inputs['click_gauche'] or self.main.inputs['enter']:
                self.hour_selected = None

            if self.main.inputs['touche_presse'] == 'r':
                random_groups(self.current_tournament)
            if self.main.inputs['touche_presse'] == '+':
                if self.hour_selected != None:
                    self.add_delay(self.current_field.calendar[ self.part+self.hour_selected])
            elif self.main.inputs['touche_presse'] == '-':
                if self.hour_selected != None:
                    self.remove_delay(self.current_field.calendar[ self.part+self.hour_selected])

            if click_in(self.main.inputs['click_gauche'], self.u11_btn):
                self.current_tournament = self.main.u11_tournament
                self.current_field = self.current_tournament.fields[0]
                self.part = 0
                self._draw_(screen)
            elif click_in(self.main.inputs['click_gauche'], self.u9_btn):
                self.current_tournament = self.u9_tournament
                self.current_field = self.current_tournament.fields[0]
                self.part = 0
                self._draw_(screen)
            elif click_in(self.main.inputs['click_gauche'], self.btn_morning):
                self.current_tournament.displaying = 'morning'
                self.current_tournament.display = 'ranking'
            elif click_in(self.main.inputs['click_gauche'], self.btn_afternoon):
                self.current_tournament.displaying = 'afternoon'
                self.current_tournament.display = 'table'
            for i in range(len(self.btn_fields)):

                if click_in(self.main.inputs['click_gauche'], self.btn_fields[i]):
                    self.current_field = self.current_tournament.fields[i]
                    self.part = 0
            for i in range(len(self.btn_score)):
                if click_in(self.main.inputs['click_gauche'], self.btn_score[i]):
                    if type(self.current_field.calendar[i+self.part].team1) == Team and type(self.current_field.calendar[i+self.part].team2) == Team:
                        self.writting_score = True
                        self.writting_score_id = i
                        if self.current_field.calendar[i+self.part].score != None:
                            self.previous_score = self.current_field.calendar[i+self.part].score
                        self.current_field.calendar[i+self.part].score = ""
                    else:
                        print('match undef')
            for i in range(len(self.btn_hour)):
                if click_in(self.main.inputs['click_gauche'], self.btn_hour[i]):
                    self.hour_selected = i
            if click_in(self.main.inputs['click_gauche'], self.maj_ranking_button):
                for i in range(len(self.current_tournament.groups)):
                    self.current_tournament.groups[i].update_ranking()

            if click_in(self.main.inputs['click_gauche'], self.btn_more_less[0]):
                if self.part > 0:
                    self.part -= 1
            if click_in(self.main.inputs['click_gauche'], self.btn_more_less[1]):
                if self.part < len(self.current_field.calendar) -8:
                    self.part += 1
            if click_in(self.main.inputs['click_gauche'], self.export_btn):
                if not self.current_tournament.groups_ended:
                        for i in range(len(self.current_tournament.groups)):
                            self.current_tournament.groups[i].update_ranking()
                else:
                    self.current_tournament.update_final_stage()
                if self.current_tournament == self.u11_tournament:
                    save(self.current_tournament)
                    print('SAVED')
                    SoundManager.play('done')
                else:
                    save_u9(self.current_tournament)
                    print('SAVED U9')
                    SoundManager.play('done')
            if self.current_tournament.groups_ended:
                if click_in(self.main.inputs['click_gauche'], self.new_round_btn):
                    self.current_tournament.update_final_stage()

            else:#if not self.current_tournament.groups_ended:
                if click_in(self.main.inputs['click_gauche'], self.upgrade_btn):
                    if self.current_tournament.create_final_stage('1/4', True):
                        self.current_tournament.groups_ended = True
                        print('done')
                    else:
                        print('Impossible')


    def _draw_(self, screen):
        screen.fill(RED)
        dim = [0, 0, int(self.main.SCR_SIZE[0]/20), int(self.main.SCR_SIZE[1]//20)]
        color = WHITE
        if self.current_tournament == self.u9_tournament: color = BLUE
        self.u9_btn = button(screen, 'U9', dim, color, border = 1)
        dim[1] += dim[3]
        color = WHITE
        if self.current_tournament == self.u11_tournament: color = BLUE
        self.u11_btn = button(screen, 'U11', dim, color, border = 1)
        dim[1] -= dim[3]
        dim[0] += dim[2]
        color = WHITE
        if self.current_tournament.displaying == 'morning': color = BLUE
        self.btn_morning = button(screen, 'AM', dim, color, border = 1)
        dim[1] += dim[3]
        color = WHITE
        if self.current_tournament.displaying == 'afternoon': color = BLUE
        self.btn_afternoon = button(screen, 'PM', dim, color, border = 1)

        size = [self.main.SCR_SIZE[0]//10*8, self.main.SCR_SIZE[1]//10]
        dim = [self.main.SCR_SIZE[0]//10,
            0, size[0]//len(self.current_tournament.fields), self.main.SCR_SIZE[1]//10]

        self.btn_fields = []
        for i in range(len(self.current_tournament.fields)):

            field = self.current_tournament.fields[i]
            self.btn_fields.append(button(screen, field, dim, border = 1))
            dim[0]+=dim[2]

        try:
            nbr_of_games = len(self.current_field.calendar)
            if nbr_of_games > 8:
                nbr_of_games = 8
        except:
            raise ValueError(self.current_tournament.__dict__,'\n\n',  self.current_field.__dict__)

        height_button = 32
        dim_btn = [self.main.SCR_SIZE[0]//10, self.main.SCR_SIZE[1]//10*2, self.main.SCR_SIZE[0]//10*8, height_button]

        self.btn_more_less= [button(screen, "+",dim_btn, border =1)]
        dim_btn[1]+=dim_btn[3]
        dim = [self.main.SCR_SIZE[0]//10,
                self.main.SCR_SIZE[1]//10*2 +height_button,
                self.main.SCR_SIZE[0]//10,
                (self.main.SCR_SIZE[1]//10*7 -height_button) //nbr_of_games]

        self.btn_score = []
        self.btn_hour = []
        nbr_loop = list(range(nbr_of_games))
        for i in nbr_loop:

            id = i +self.part
            if type(self.current_field.calendar[id]) == Match:

                dim_hour = [0, dim[1], dim[0], dim[3]]
                color = WHITE
                if self.hour_selected == i:
                    color = BLUE
                self.btn_hour.append(
            button(screen, self.current_field.calendar[id].hour, dim_hour, color, border = 1)
                )
                if self.current_field.calendar[id].type == 'round':
                    button(screen, self.current_field.calendar[id].round, dim, border=1)
                else:
                    button(screen, self.current_field.calendar[id].group, dim, border=1)
                dim[0] += dim[2]
                dim[2] = self.main.SCR_SIZE[0]//10*3
                button(screen, self.current_field.calendar[id].team1, dim, border=1)
                dim[0]+=dim[2]
                dim[2] = self.main.SCR_SIZE[0]//10
                if self.current_field.calendar[id].score == None:
                    score = "-"
                else:
                    score = self.current_field.calendar[id].score
                color = WHITE
                if self.writting_score_id == i:
                    color = BLUE
                self.btn_score.append(button(screen, score, dim, color, border=1))
                dim[0]+=dim[2]
                dim[2] = self.main.SCR_SIZE[0]//10*3
                button(screen, self.current_field.calendar[id].team2, dim, border=1)

                dim[0]-=dim[2]
                dim[2] = self.main.SCR_SIZE[0]//10
                dim[0]-=dim[2]
                dim[0]-=dim[2]

                dim[1]+=dim[3]
                dim_btn[1] += dim[3]
            else:
                dim_hour = [0, dim[1], dim[0], dim[3]]
                color = WHITE
                if self.hour_selected == i:
                    color = BLUE
                self.btn_hour.append(
            button(screen, self.current_field.calendar[id], dim_hour, color, border = 1)
                )
                dim[2]*=8

                self.btn_score.append(button(screen, 'Pas de match', dim, border = 1))
                dim[2] = self.main.SCR_SIZE[0]//10
                dim[1]+=dim[3]
                dim_btn[1] += dim[3]




        height = self.main.SCR_SIZE[1]//10
        dim = [0, self.main.SCR_SIZE[1] - height, dim[2], height]
        self.maj_ranking_button = button(screen, 'MAJ', dim, border = 1)
        dim = [self.main.SCR_SIZE[0] - dim[2], self.main.SCR_SIZE[1] - height, dim[2], height]
        self.export_btn = button(screen, 'Afficher', dim, border = 1)
        self.btn_more_less.append(button(screen, '-', dim_btn, border = 1))
        dim = [self.main.SCR_SIZE[0] - dim[2], self.main.SCR_SIZE[1] - height*2, dim[2], height]
        if self.current_tournament.groups_ended:
            self.new_round_btn = button(screen, 'Suivant', dim, border = 1)
            dim[1]-= dim[3]
        if not self.current_tournament.groups_ended:
            self.upgrade_btn = button(screen, 'FIN Groupe', dim, border = 1)

    def write_score(self):
        score = self.current_field.calendar[self.writting_score_id + self.part].score
        if self.main.inputs['enter'] or self.main.inputs['click_gauche']:
            try:
                self.save_score(self.writting_score_id + self.part)
                self.writting_score = False
                self.writting_score_id = None
            except:
                SoundManager.play('error')
                print('INVALID INPUT')
        elif self.main.inputs['backspace'] and len(score)>0:
            self.current_field.calendar[self.writting_score_id + self.part].score = self.current_field.calendar[self.writting_score_id + self.part].score[:-1]
        elif self.main.inputs['touche_presse'].isnumeric() :
            self.current_field.calendar[self.writting_score_id + self.part].score += self.main.inputs['touche_presse']
        elif self.main.inputs['touche_presse']=="-" or self.main.inputs['space']:
            self.current_field.calendar[self.writting_score_id + self.part].score +="-"
        elif self.main.inputs['touche_presse']=="(" or self.main.inputs['touche_presse']==")":
            self.current_field.calendar[self.writting_score_id + self.part].score += self.main.inputs['touche_presse']



    def save_score(self, id):
        try:
            self.change_score(id)
            print('score modifié')
        except:
            pass
        match = self.current_field.calendar[id]
        score = match.score
        x = methode.search_caractere(score, '-')
        if methode.search_caractere(score, '(') == 0 and type(methode.search_caractere(score, '(')) == int:
            if score[0] != '(':
                print('oups')
                raise ValueError
            score_team1 = score[:x]
            score_team2 = score[x+1:]

            #get penalty team 1
            y = methode.search_caractere(score_team1, ')')
            penalty_team1 = int(score_team1[1:y])
            score_team1 = int(score_team1[y+1:])

            #get penalty team 1
            y = methode.search_caractere(score_team2, '(')
            penalty_team2 = int(score_team2[y+1:-1])
            score_team2 = int(score_team2[:y])
            if score_team1 != score_team2:
                raise ValueError
            elif penalty_team1 == penalty_team2:
                raise ValueError
            match.score_int = [score_team1, score_team2, penalty_team1, penalty_team2]

        else:
            score_team1 = int(score[:x])
            score_team2 = int(score[x+1:])

            if score_team1 == score_team2 and match.type == 'round':
                raise ValueError

            match.score_int = [score_team1, score_team2]
        match.winner
        match.looser
        self.current_tournament.goals += score_team1 + score_team2
        print(self.current_tournament.goals)
        if match.type == 'groups':


            match.team1.goal_for += score_team1
            match.team2.goal_for += score_team2

            match.team1.goal_against += score_team2
            match.team2.goal_against += score_team1

            match.team1.goal_diff += score_team1 - score_team2
            match.team2.goal_diff += score_team2 - score_team1

            match.team1.match_played += 1
            match.team2.match_played += 1

            if score_team1 > score_team2:
                match.team1.points += points_win
                match.team2.points += points_defeat
            elif score_team2 > score_team1:
                match.team1.points += points_defeat
                match.team2.points += points_win
            else:
                match.team1.points += points_draw
                match.team2.points += points_draw
    def change_score(self, id):
        score = self.previous_score

        match = self.current_field.calendar[id]
        if match.type == 'groups':
            x = methode.search_caractere(score, '-')
            score_team1 = int(score[:x])
            score_team2 = int(score[x+1:])

            match.team1.goal_for -= score_team1
            match.team2.goal_for -= score_team2

            match.team1.goal_against -= score_team2
            match.team2.goal_against -= score_team1

            match.team1.goal_diff -= score_team1 - score_team2
            match.team2.goal_diff -= score_team2 - score_team1

            match.team1.match_played -= 1
            match.team2.match_played -= 1

            if score_team1 > score_team2:
                match.team1.points -= points_win
                match.team2.points -= points_defeat
            elif score_team2 > score_team1:
                match.team1.points -= points_defeat
                match.team2.points -= points_win
            else:
                match.team1.points -= points_draw
                match.team2.points -= points_draw
            self.current_tournament.goals -= score_team1
            self.current_tournament.goals -= score_team2
        del self.previous_score

    def add_delay(self, match):
        calendar = self.current_field.calendar
        found = False
        for i in range(len(calendar)):
            if not found and calendar[i]!= match:

                continue
            if found and calendar[i].hour == self.current_tournament.hour_game[1]:
                break
            found = True
            if type(calendar[i]) == Match:
                calendar[i].hour.add_minutes(1)
                for j in range(len(self.current_tournament.fields)):
                    if i < len(self.current_tournament.fields[j].calendar):
                        match = self.current_tournament.fields[j].calendar[i]
                        if type(match) != Match:

                            match.add_minutes(1)

            elif type(calendar[i]) == Hour:
                for j in range(len(self.current_tournament.fields)):
                    if i < len(self.current_tournament.fields[j].calendar):
                        match = self.current_tournament.fields[j].calendar[i]
                        if type(match) == Match:

                            match.hour.add_minutes(1)
                        else:
                            match.add_minutes(1)
    def remove_delay(self, match):
        calendar = self.current_field.calendar
        found = False
        for i in range(len(calendar)):
            if not found and calendar[i]!= match:

                continue
            if found and calendar[i].hour == self.current_tournament.hour_game[1]:
                break
            found = True
            if type(calendar[i]) == Match:
                calendar[i].hour.add_minutes(-1)
                for j in range(len(self.current_tournament.fields)):
                    try:match_i = self.current_tournament.fields[j].calendar[i]
                    except:
                        if len(self.current_tournament.fields[j].calendar)<=i:
                            pass
                        else:
                            raise ValueError(i,j,len(self.current_tournament.fields[j].calendar))
                    if type(match_i) != Match:

                        match_i.add_minutes(-1)

            elif type(calendar[i]) == Hour:
                for j in range(len(self.current_tournament.fields)):
                    match_i = self.current_tournament.fields[j].calendar[i]
                    if type(match_i) == Match:

                        match_i.hour.add_minutes(-1)
                    else:
                        match_i.add_minutes(-1)


def create_groups(team:list, groups, num_by_group):
    team = team.copy()


    for i in range(len(groups)):
        for j in range(len(groups[i])):
            a = team[randint(0,len(team)-1)]
            team.remove(a)
            groups[i][j]=a

    return groups
def create_groups1(team:list,  num_by_group):
    team = team.copy()
    groups = [None] * (len(team)//num_by_group)

    for i in range(len(groups)):
        groups[i] = []
        for j in range(len(groups[i])):
            a = team[randint(0,len(team)-1)]
            team.remove(a)
            groups[i].append(a)

    return groups

def random_groups(tournament):
    for i in range(len(tournament.calendar)):
        if tournament.calendar[i].type == 'round':
            break
        tournament.calendar[i].score = str(randint(0,5)) +'-' + str(randint(0,5))
        match = tournament.calendar[i]
        score = match.score
        x = methode.search_caractere(score, '-')
        if methode.search_caractere(score, '(') == 0 and False:
            if score[0] != '(':
                print('oups')
                raise ValueError
            score_team1 = score[:x]
            score_team2 = score[x+1:]

            #get penalty team 1
            y = methode.search_caractere(score_team1, ')')
            penalty_team1 = int(score_team1[1:y])
            score_team1 = int(score_team1[y+1:])

            #get penalty team 1
            y = methode.search_caractere(score_team2, '(')
            penalty_team2 = int(score_team2[y+1:-1])
            score_team2 = int(score_team2[:y])
            if score_team1 != score_team2:
                raise ValueError
            elif penalty_team1 == penalty_team2:
                raise ValueError
            match.score_int = [score_team1, score_team2, penalty_team1, penalty_team2]

        else:
            score_team1 = int(score[:x])
            score_team2 = int(score[x+1:])

            match.score_int = [score_team1, score_team2]
        match.winner
        match.looser
        tournament.goals += score_team1 +score_team2
        if match.type == 'groups':


            match.team1.goal_for += score_team1
            match.team2.goal_for += score_team2

            match.team1.goal_against += score_team2
            match.team2.goal_against += score_team1

            match.team1.goal_diff += score_team1 - score_team2
            match.team2.goal_diff += score_team2 - score_team1

            match.team1.match_played += 1
            match.team2.match_played += 1

            if score_team1 > score_team2:
                match.team1.points += points_win
                match.team2.points += points_defeat
            elif score_team2 > score_team1:
                match.team1.points += points_defeat
                match.team2.points += points_win
            else:
                match.team1.points += points_draw
                match.team2.points += points_draw

def sort_calendar_by_hour(match: Match):
    return match.hour.hour
def sort_calendar_by_minute(match: Match):
    return match.hour.minute

def same_team(match1:Match, match2:Match):
    if match1.team1 == match2.team2:
        return True
    if match1.team1 == match2.team1:
        return True
    if match1.team2 == match2.team1:
        return True
    if match1.team2 == match2.team2:
        return True
    return False

def max_len(list: list, id = False):
    max = -1
    id_max = None
    for i in range(len(list)):
        if len(list[i]) > max:
            max= len(list[i])
            id_max = i
    if id:
        return id_max
    return max




t = [Team('C'),
Team('D'),
Team('Oizé-Cérans 2'),
Team('US Guécélard 1'),
Team('Mayet 1'),
Team('Moncé'),
Team('Oizé-Cérans 1'),
Team('US Guécélard 2'),
Team('A'),
Team('B'),
Team('Oizé-Cérans 3'),
Team('Aune'),
Team('Mayet 2'),
Team('Moncé 2'),
Team('Aune 2'),
Team('La suze')]

points_win = 4
points_draw = 2
points_defeat = 1





