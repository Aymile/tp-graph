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
            dataLine=l.split(",")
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

# à vous d'écrire une fonction
# comme ceci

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
    visite={i:None for i in graph}
    a_visiter={i for i in graph}
    queue={i:float(inf) for i in graph}    
    while a_visiter!={}:
        poidsMin=min(list(queue.keys()))
        visite[queue[poidsMin][-1]]=poidsMin
        check[queue[poidsMin][-1]]=1
        current=queue[poidsMin][-1]
        queue[poidsMin].pop()
        if len(queue[poidsMin])==0:
            del queue[poidsMin]
        sommets=graph[current].keys()
        for i in sommets:
            if visite[i]==None:
                poids=visite[current]+graph[current][i]
                if not poids in queue:
                    queue[poids]=[]
                queue[poids].append(i)
                 
    return visite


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
    def key_min(graphe):
        ifxmin=None
        MIN=float("inf")
        for i in graphe:
            if MIN>graphe[i]:
                MIN=graphe[i]
                ifxmin=i
        return ifxmin,MIN
    visite={i:None for i in graph}
    queue={i:float("inf") for i in graph}    
    queue[v1]=0
    while queue!={} and set(queue.values())!={float("inf")}:
        current,poidsMin=key_min(queue)
        visite[current]=poidsMin
        del queue[current]
        for i in graph[current].keys():
            if visite[i]==None:
                poids=visite[current]+graph[current][i]
                if poids<=queue[i]:
                    queue[i]=poids
    return visite[v2]

assert shortest_distance(G, 'a', 'f') == 23
assert shortest_distance(G, 'a', 'e') == 20
assert shortest_distance(G, 'c', 'b') is None



