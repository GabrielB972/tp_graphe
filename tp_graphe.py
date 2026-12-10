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


def reachables(graph,s):
    reached=set()   #Résultat ie notre set de sommets
    reached.add(s)
    visit=[]    #Liste des sommets futurs à visiter
    visit.append(s)
    while len(visit)>0 :
        d=visit.pop(0)
        if d in graph :
            for a in graph[d] :
                if a not in reached :   #Si le sommet a déjà été visité où est déjà marqué comme à visiter rien ne sert de le rajouter (certifie qu'on ne se perdra pas dans des cycles)
                    visit.append(a)    #Le sommet a est atteignable il va donc falloir le visiter on l'ajoute donc aux sommets à visiter    
                    reached.add(a)      #Même s'il n'a pas encore été atteint il le sera donc on l'ajoute aux sommets atteignables
    return reached


def shortest_distance(graph,v1,v2):
    if v2 not in reachables(graph,v1) :  #Avant de trouver le plus court chemin on vérifie qu'un chemin existe
        return None
    distance = {}   #On créer un dictionnaire des sommets à partir du graphe oùon met la distance à v1 initialement (à priori +infini) qu'on modélisera par None pour ne pas importer math
    for s in graph :
        distance[s]= None
    distance[v1]=0 #On initialise
    file_prio=[(v1,0)] #On initialise la file de priorité avec chaque élément dedans constitué de (sommet,distance à v1)
    while len(file_prio)>0 :
        s,dist=file_prio.pop(0)
        if s==v2 :
            return dist
        if s in graph :
            for v in graph[s] :
                if distance[v]==None or distance[v]> dist+graph[s][v] :
                    distance[v]=dist+graph[s][v]  #Calcul de la distance à v1 par le point s
                    file_prio=[(u,d) for u,d in file_prio if u!=v] #enlève v de la file de priorité s'il y était déjà pour pouvoir le remettre avec la bonne distance
                    file_prio.append((v,distance[v])) #rajouter v avec la bonne distance
                    file_prio.sort(key=lambda x:x[1]) #trie la liste à partir de la distance (j'ai trouvé ça sur internet plutôt que de retaper un code de trie avec une complexité horrible)
    

#Mon idée est de faire le même programme mais de rajouter un dictionnaire antécédent qui retient pour chaque sommet, le sommet d'avant dans le plus court chemin                
def shortest_path(graph,v1,v2):
    if v2 not in reachables(graph,v1) :  #Avant de trouver le plus court chemin on vérifie qu'un chemin existe
        return None
    distance = {}   #On créer un dictionnaire des sommets à partir du graphe oùon met la distance à v1 initialement (à priori +infini) qu'on modélisera par None pour ne pas importer math
    pred = {}
    for s in graph :
        distance[s]= None
    distance[v1]=0 #On initialise
    file_prio=[(v1,0)] #On initialise la file de priorité avec chaque élément dedans constitué de (sommet,distance à v1)
    while len(file_prio)>0 :
        s,dist=file_prio.pop(0)
        if s==v2 :
            break
        if s in graph :
            for v in graph[s] :
                if distance[v]==None or distance[v]> dist+graph[s][v] :
                    distance[v]=dist+graph[s][v]  #Calcul de la distance à v1 par le point s
                    file_prio=[(u,d) for u,d in file_prio if u!=v] #enlève v de la file de priorité s'il y était déjà pour pouvoir le remettre avec la bonne distance
                    file_prio.append((v,distance[v])) #rajouter v avec la bonne distance
                    file_prio.sort(key=lambda x:x[1])
                    pred[v]=s  #s est maintenant le sommet qui permet d'atteindre v depuis v1 dans le plus court chemin actuellement découvert
    chemin = [v2]
    v=v2
    while v!=v1 :
        v=pred[v]
        chemin.insert(0,v) #rajoute au début pour avoir le chemin dans le sens direct mais c'est plus coûteux, on peut faire le choix de l'avoir à l'envers avec .append()
    return (chemin,distance[v2])    
        








# pour vérifier: doit retourner True
# ceci n'est pas forcément une bonne idée
G = {'a': {'b': 7, 'd': 9, 'c': 14},
 'b': {'d': 10, 'e': 15},
 'c': {'d': 2, 'f': 9},
 'd': {'e': 11},
 'e': {'f': 6},
 'f': {}}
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

# un graphe voisin de notre graphe témoin, mais avec des boucles
# parce que sinon c'est pas drôle

reach = parse_graph("data/reach.csv")
# pareil sur le graphe témoin du départ
# on énumère à la main les sommets à tester 
# et les résultats attendus

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

# on vérifie pour chacun qu'on
# obtient bien le résultat attendu
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")
if shortest_distance(G, 'a', 'f') == 23 :
    print("youpi1")
else : print("non1")

if shortest_distance(G, 'a', 'e') == 20 :
    print("youpi2")
else : print("non2")

if shortest_distance(G, 'c', 'b') is None :
    print("youpi3")
else : print("non3")

print(shortest_path(G,'a','f'))
#Je n'ai pas réussi à faire marcher la partie sur games of thrones pour tester le dernier mais je suis quasiment persuadé qu'il marche