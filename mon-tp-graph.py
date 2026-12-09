#%%
# par exemple
graph_as_list = [
  ['a', 14, 'c'],
  ['a', 9, 'd'],
  ['a', 7, 'b'],
  ['a', 7, 'b'],
  ['b', 10, 'd'],
  ...
]

#Cette structure n'est pas adaptée car pour savoir si on veut savoir si une arête existe, il faut au
#pire parcourir toute la liste ,alors qu'avec un dictionnaire on va beaucoup plus vite!

# par exemple
import numpy as np
graph_as_matrix = (
    np.array([
        [0, 7,14, 9, 0, 0],
        [0, 0, 0,10,15, 0],
        [0, 0, 0, 2, 0, 9],
        [0, 0, 0, 0,11, 0],
        [0, 0, 0, 0, 0, 6],
        [0, 0, 0, 0, 0, 0]]),
    ['a', 'b', 'c', 'd', 'e', 'f'])


#Cette structure est plus adaptée, mais encore une fois on stocke beaucoup de 0, ce qui prend
#inutilement de la place dans la mémoire!!!!

#A la place, j'utiliserai un dictionnnaire d'adjacence!

# comment feriez-vous ?
my_graph ={"a":{"d":9,"c":14,"b":7},
           "b":{...}}

#%% Exercice 1:

# ceci n'est pas forcément une bonne idée

G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f':{}
    # et on s'arrête là, car 'f' n'a pas d'arête de sortie
}


def parse_graph(graph):
    dico={}
    with open(graph) as g:
        for l in g.readlines():
            dataLine=l.replace(" ","").split(",")
            if not dataLine[0] in dico:
                dico[dataLine[0]]={}
            if not dataLine[1] in dico:
                dico[dataLine[1]]={}
            dico[dataLine[0]][dataLine[1]]=int(dataLine[2])
    return dico

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
g2ref == parse_graph("data/graph-2.csv")

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
g3ref == parse_graph("data/graph-3.csv")


#%% Exercice 2: nombre d'arêtes

def number_vertices(graph):
    """
    returns number of vertices
    
    Parameters:
      graph: implemented as a dictionary of adjacency dictionaries
      
    Returns:
      int: number of vertices
    """
    return len(graph.keys())

#%% Exercice 3: parcours en largeur

def reachables(graph, s):
    """
    computes the set of reachable vertices in a graph from source s

    Parameters:
      graph: a graph implemented as a dict of adjacency dicts
      s: the source vertex
    Returns:
      a set of vertices in graph
    """
    visite=set()
    queue=[s]
    while queue!=[]:
        current=queue.pop()
        visite.add(current)
        for i in graph[current]:
            if not i in visite:
                queue.append(i)
    return visite

#%% Exercice 4: Algorithme de Dijkstra

def shortest_distance(graph, v1, v2):
    """
    this function computes the length of the shortest path
    in graph between v1 and v2
    
    Parameters:
      graph: a graph described as a dictionary of dictionaries
      v1: the source vertex
      v2: the destination vertex
    Returns:
      int: the length of the shortest path, or None 
    """
    #ON commence par code une petite fonction qui permet de trouver dans un dicitonnaire
    #La plus petite valeur et la clé donnant cette valeur
    def key_min(graphe):
        ifxmin=None
        MIN=float("inf")
        for i in graphe:
            if MIN>graphe[i]:
                MIN=graphe[i]
                ifxmin=i
        return ifxmin,MIN
    visite={i:None for i in graph}
    queue={v1:0}# C'est l'équivalent d'une queue (même si on cherche toujours le min, c'est
    #plus comme une file d'attente   
    #On initialise la file d'attente pour traiter le premeir sommet
    while queue!={} and visite[v2]==None:
        current,poidsMin=key_min(queue) #On traite le sommet current
        visite[current]=poidsMin #On lui assigne de façon définitive son poids
        del queue[current] #On l'a traité, donc on peut supprimer de la file d'attente
        for i in graph[current].keys():
            if visite[i]==None:
                poids=visite[current]+graph[current][i]
                #Si le poids est plus petit, on a trouvé un chemin plus court que celui précédent
                #donc on le remplace par le nouveau poids 
                if not i in queue or poids<=queue[i]: # Python est génial donc on peut vérifier que la première (vérifier la deuxième ferait une erreur)
                    queue[i]=poids
    return visite[v2]

assert shortest_distance(G, 'a', 'f') == 23
assert shortest_distance(G, 'a', 'e') == 20
assert shortest_distance(G, 'c', 'b') is None

G2 = parse_graph('data/graph-2.csv')
assert shortest_distance(G2, 'v1', 'v6')==5

GD2 = parse_graph("data/dense-2.csv")
assert shortest_distance(GD2, "1x1", "2x2") == 4
#Le test était impossible parce que c'était écrit "2x2" alors qu'il
#y a un espace dans le vrai

GD3 = parse_graph("data/dense-3.csv")
assert shortest_distance(GD3, "1x1", "3x3") == 6

GD4 = parse_graph("data/dense-4.csv")
assert shortest_distance(GD4, "1x1", "4x4") == 8









# %% Exercice 5: Shortest path

def shortest_path(graph, v1, v2):
    """
    same as shortest_distance but returns a tuple
    (distance, path)
    path being a list of vertices
    """
    def key_min(graphe):
        ifxmin=None
        MIN=(float("inf"),None)
        for i in graphe:
            if MIN[0]>graphe[i][0]:
                MIN=graphe[i]
                ifxmin=i
        return ifxmin,MIN
    visite={i:(None,()) for i in graph}
    queue={v1:(0,())}
    while queue!={} and visite[v2]==(None,()):
        current,poidsMin_et_ancetres=key_min(queue)
        visite[current]=poidsMin_et_ancetres
        del queue[current]
        for i in graph[current].keys():
            if visite[i][0]==None:
                poids=visite[current][0]+graph[current][i]
                if not i in queue or poids<=queue[i][0]: # Python est génial donc on peut vérifier que la première (vérifier la deuxième ferait une erreur)
                    queue[i]=(poids,visite[current][1]+(current,))
    visite[v2]=(visite[v2][0],visite[v2][1]+(v2,))
    if visite[v2][0]==None:
        return None #On est obligé sinon les tests passent pas
    return visite[v2]



# %% Création du graphe de game of throne

import requests

thrones_url = "https://raw.githubusercontent.com/pupimvictor/NetworkOfThrones/master/stormofswords.csv"


def to_graph(url):
    get_request = requests.get(url)
    text_data = get_request.text
    i=0
    while text_data[i:i+1]!="\n":
        i+=1
    with open("data/thrones.csv",mode="w",encoding="utf-8") as f:
        f.write(text_data[i+1:])

#to_graph(thrones_url)
#%% Travail sur le graphe de GOT


thrones = parse_graph("data/thrones.csv")

assert number_vertices(thrones) == 107


# ce personnage semble assez central

assert len(reachables(thrones, 'Eddard')) == 88

# pas mal non plus

assert len(reachables(thrones, 'Bran')) == 42

# plus secondaire déjà

assert len(reachables(thrones, 'Davos')) == 3

# pas trop populaire non plus

assert len(reachables(thrones, 'Shireen')) == 4

# des plus courts chemins
d, path = shortest_path(thrones, 'Eddard', 'Doran')
assert d == 15 and len(path) == 4 and 'Catelyn' in path

d, path = shortest_path(thrones, 'Eddard', 'Margaery')
assert d == 17 and set(path) == {'Eddard', 'Sansa', 'Renly', 'Margaery'}

(d, path) = shortest_path(thrones, 'Daenerys', 'Karl')

assert d == 38 and path == ('Daenerys', 'Viserys', 'Tyrion', 'Janos', 'Mance', 'Craster', 'Karl')

assert shortest_path(thrones, 'Margaery', 'Eddard') is None





