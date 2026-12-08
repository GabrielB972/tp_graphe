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
    