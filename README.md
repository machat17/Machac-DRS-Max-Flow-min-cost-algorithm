# Machac-DRS-Max-Flow-min-cost-algorithm

Program realizing Max flow min cost algorithm with multiple sources and drains.
Program also supports custom capacity and cost per unit of the source and drain nodes.
Graph is loaded from a file, optimal solution is both saved as a file and plotted as a graph.


# Input file format:
unused line -> can be used for description of the file
list of source nodes names, splitted by " ", capacity and weight writen with "~" to node name
list of drain nodes names, splitted by " ", capacity and weight writen with "~" to node name
empty line
list of edges (1 edge per line)-> format: 4 parameters splitted by " "
"start node" "end node" "weight(must be int)" "capacity(must be int)"



# example of input file
'''
Weighted directed graph with flow capacity. Source nodes, sink nodes, edges[from node, to node, weight(must be int), capacity(must be int)], add '~' behind node name (only in source/sink list) to define capacity of the node(f~2 == node f with capacity 2). Add second '~' character to define weight of the node (consuming/generating per unit).
a b~2
f e~2~2

a b 2 5
a c 1 7
b d 4 8
c b 3 8
c d 3 4
c e 2 2
d f 2 3
d e 2 7
e f 1 8
'''


