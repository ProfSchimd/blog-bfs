class Graph:
    def __init__(self):
        self.nodes = {}
        
    def add(self, node, update=False):
        if self.nodes.get(node.label) and not update:
            return None
        self.nodes.update({node.label: node})
        
class GraphNode:
    def __init__(self, label, neighbors=None):
        self.label = label
        self.neighbors = []
        if neighbors:
            self.neighbors.append(neighbors)
            
    def addNeighbor(self, node):
        self.neighbors.append(node)
        
    def __str__(self):
        s = f"[{self.label}]"
        for n in self.neighbors:
            s += f" -> {n.label}"
        return s
    
    
def BFS(G, s):
    for u in G.nodes.values():
        u.color = "White"
        u.dist = -1
        u.pred = None
    s.color = "Gray"
    s.dist = 0
    queue = []
    queue.append(s)
    while(len(queue) > 0):
        v = queue.pop(0)
        for u in v.neighbors:
            if u.color == "White":
                u.color = "Gray"
                u.dist = v.dist + 1
                u.pred = v
                queue.append(u)
            v.color = "Black"
        
def main():
    g = Graph()
    nA = GraphNode("A")
    nB = GraphNode("B")
    nC = GraphNode("C")
    nD = GraphNode("D")
    nE = GraphNode("E")
    
    nA.addNeighbor(nB)
    nA.addNeighbor(nC)
    nA.addNeighbor(nD)
    
    nB.addNeighbor(nA)
    nB.addNeighbor(nC)
    
    nC.addNeighbor(nA)
    nC.addNeighbor(nB)
    nC.addNeighbor(nD)
    nC.addNeighbor(nE)
    
    nD.addNeighbor(nA)
    nD.addNeighbor(nC)
    
    nE.addNeighbor(nC)
    
    g.add(nA)
    g.add(nB)
    g.add(nC)
    g.add(nD)
    g.add(nE)
    
    BFS(g, nB)
    for u in g.nodes.values():
        print(f"{u.label} {u.dist} {u.pred.label if u.pred is not None else '-'}")

if __name__ == "__main__":
    main()
