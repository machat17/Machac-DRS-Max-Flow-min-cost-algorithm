Machac-DRS-Max-Flow-min-cost-algorithm

Program realizing Max flow min cost algorithm with multiple sources and drains. Program also supports custom capacity and cost per unit of the source and drain nodes. Graph is loaded from a file, optimal solution is both saved as a file and plotted as a graph. Names of the files can be defined using input parameters; default names are used otherwise

Main program is realized in "max_flow.py". Founded solution can be plotted from solution file using "plot_flow.py". Several examples of input files are saved in "graphs" folder.




Input file format:
unused line -> can be used for description of the file
list of source nodes names, splitted by " ", capacity and weight writen with "~" to node name
list of drain nodes names, splitted by " ", capacity and weight writen with "~" to node name
unused line
list of edges (1 edge per line)-> format: 4 parameters splitted by " "
"start node" "end node" "weight(must be int)" "capacity(must be int)"



example of input file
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





Principe:
Algorithm load graph from the file into networkx.DiGraph()
Task is simplified to simple 1 source 1 drain task by adding supersource and superdrain nodes.
Optimize using networkx.max_flow_min_cost() -> combination of Highest-label preflow-push (HLPP) and Network simplex algorithm
remove supersource and superdrain nodes.
Plot and save solution




SOURCES:
HLPP algorithm description: https://www.youtube.com/watch?v=LjNzXyjMu5w
R. Barr, F. Glover, D. Klingman. Enhancement of spanning tree labeling procedures for network optimization. INFOR 17(1):16--34. 1979.
Z. Kiraly, P. Kovacs. Efficient implementation of minimum-cost flow algorithms. Acta Universitatis Sapientiae, Informatica 4(1):67--118. 2012.
Ford, L. R., & Fulkerson, D. R. (1956). Maximal flow through a network. Canadian Journal of Mathematics, 8, 399-404.
Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1(1), 269-271. 
Wang, L., et al. (2023). Resilient Supply Chain Network Design via Stochastic Max-Flow Optimization. Transportation Research Part E: Logistics and Transportation Review, 170, 103014. 
R. Cerulli, M. Gentili, A. Iossa, Efficient preflow push algorithms, Computers & Operations Research, Volume 35, Issue 8, 2008
Tunçel, L. On the complexity of preflow-push algorithms for maximum-flow problems. Algorithmica 11, 353–359 (1994). https://doi.org/10.1007/BF01187018
Cunningham, W.H. A network simplex method. Mathematical Programming 11, 105–116 (1976). https://doi.org/10.1007/BF01580379
Orlin, J.B. A polynomial time primal network simplex algorithm for minimum cost flows. Mathematical Programming 78, 109–129 (1997). https://doi.org/10.1007/BF02614365

