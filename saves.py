# Créé par PIERRE.PELLEROT, le 23/12/2023 en Python 3.7

from pickle import dump, load


def save(tournament):
    file = open('ESS.txt', 'wb')
    dump(tournament, file)
    file.close()
    #print('ok')

def load_tournament():
    print('-'*20, 'U11 CHARGEMENT', '-'*20)
    file = open('ESS.txt', 'rb')
    x = load(file)
    return x

def save_u9(tournament):
    file = open('U9.txt', 'wb')
    dump(tournament, file)
    file.close()
    #print('ok')

def load_tournament_u9():
    #print('-'*20, 'U9 CHARGEMENT', '-'*20)
    file = open('U9.txt', 'rb')
    x = load(file)
    return x

#load_tournament()