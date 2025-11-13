from dsc40graph import UndirectedGraph

def assign_good_and_evil(graph):
    all_nodes = list(graph.nodes)
    node_rels = {}

    # account for nodes with edges
    for edge in list(graph.edges):
        if edge[0] not in node_rels and edge[1] not in node_rels:
            node_rels[edge[0]] = 'good'
            node_rels[edge[1]] = 'evil'
        elif edge[0] in node_rels and edge[1] not in node_rels:
            neighbors = list(graph.neighbors(edge[1]))
            if len(neighbors) == 2 and set(neighbors).issubset(node_rels.keys()) and node_rels[neighbors[0]] != node_rels[neighbors[1]]:
                return None
            node_rels[edge[1]] = 'good' if node_rels[edge[0]] == "evil" else "evil"
        # if the other way around
        else:
            neighbors = list(graph.neighbors(edge[0]))
            if len(neighbors) == 2 and set(neighbors).issubset(node_rels.keys()) and node_rels[neighbors[0]] != node_rels[neighbors[1]]:
                return None
            node_rels[edge[0]] = 'good' if node_rels[edge[1]] == "evil" else "evil"
    
    # account for nodes with no edges
    for node in list(graph.nodes):
        if node not in node_rels.keys():
            node_rels[node] = 'good'
    
    return node_rels


# def main():
#     graph = UndirectedGraph()
#     graph.add_edge('Michigan', 'OSU')
#     graph.add_edge('USC', 'OSU')
#     graph.add_edge('USC', 'UCB')
#     graph.add_node('UCSD')
#     print(assign_good_and_evil(graph))

# main()