def parse_graph(graph) :
    rep = {}
    sommets = {}
    with open(graph,"r") as f :
        for ligne in f :
            ligne=ligne.rstrip()         #On nettoie la ligne pour garder ce qui nous intéresse
            l=ligne.split(',')
            if l[1] not in sommets :
                sommets[l[1]]=""      #On fait un catalogue des sommets qui sont atteints (donc que l'on considère existants)
            if l[0] not in rep :
                rep[l[0]]={l[1] : int(l[-1])}  #On créer le dictionnaire puisque ce sommet n'a jamais été visité
            else : 
                rep[l[0]][l[1]]=int(l[-1]) #On rajoute au dictionnaire attaché à f[0] le nouveau sommet d'arrivée et le poids associé
        for s in sommets :         #On parcourt les sommets et on les rajoute dan sla représentation s'ils n'y sont pas
            if s not in rep :
                rep[s]= {}           
        return rep


def number_vertices(graph):
    c=0
    sommets = {}   #On créer un dictionnaire des sommets à partir du graphe (on n'a pas besoin de tester si on a déjà mis le sommet dans le dictionnaire puisqu'on se fiche de la valeur associée)
    for s in graph :
        sommets[s]=""
        for a in graph[s] :
            sommets[a]=""
    for s in sommets :
        c+=1        
    return c


def reachables



# pour vérifier: doit retourner True
# ceci n'est pas forcément une bonne idée
G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    # et on s'arrête là, car 'f' n'a pas d'arête de sortie
}
# et ceci doit être True aussi

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
g2ref == parse_graph("data/graph-2.csv")
# et ceci doit être True aussi

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
g3ref == parse_graph("data/graph-3.csv")
(   number_vertices(G) == 6 and number_vertices(g2ref) == 6 and number_vertices(g3ref) == 7)     