import networkx as nx
import matplotlib.pyplot as plt
from automobile import Automobile

# Creo il mio oggetto grafo.
# Se voglio un simple graph, con un solo arco tra i nodi, scrivo g = nx.Graph().
# Quello di seguito è un grafo direzionato.
g = nx.DiGraph()

# Creo i nodi.
g.add_node(1)
g.add_node(2)
g.add_node("pippo")

# Creo gli archi.
# Se creo un arco tra un nodo che esiste ed uno che non esiste, il sistema crea automaticamente quello non esistente.
g.add_edge(1, 2)
g.add_edge(1, 3, peso = 5)

# Posso usare come nodo qualsiasi oggetto, purché esso sia hashable.
# Dunque, implemento __hash()__.
# auto = Automobile("FJ198CV", "Bianco", "Nero")
# g.add_node(auto)

print(g)
print(g[1]) # Un dizionario dei nodi connessi a 1.
print(g[1][3]) # Un arco.
print(g[1][3]["peso"]) # Il peso dell'arco da 1 a 3.

# Se il grafo è non direzionato, gli archi rimarranno uguali.
# Se è direzionato, verrà aggiunto.
g.add_edge(2,1)

# Stampo tutti i nodi.
nodi = g.nodes
print(nodi)

# Stampo tutti gli archi.
archi = g.edges
print(archi)

# Esempi di operazioni riguardo il grafo.
# 1.
if 7 in g.nodes:
    print("Nodo presente")
else:
    print("Nodo assente")
# 2.
for n in g.nodes:
    print(n)
# 3.
densita = nx.density(g)
print(f"Densita: {densita}")

# Disegno il grafo.
nx.draw(g,
        connectionstyle=["arc3,rad=0.1","arc3,rad=0.5"],
        with_labels=True,
        arrows=True)
plt.show()

# Esempio di multigrafo.
mg = nx.MultiGraph() # MultiDiGraph.
mg.add_node(1)
mg.add_node(2)
mg.add_edge(1, 2, peso = 5)
mg.add_edge(1, 2, peso = 7)