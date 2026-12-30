import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import sys
import os

# compute max flow min cost for imported directed weighted graph with defined edge cappacity
# program also supports multiple sources/drains; capacity and weight of sources/drains


# Input file:

# Weighted directed graph with flow capacity. Source nodes, sink nodes, edges[from node, to node,
# weight(must be int), capacity(must be int)], add '~' behind node name (only in source/sink list)
# to define capacity of the node(f~2 == node f with capacity 2). Add second '~' character to define
# weight of the node (consuming/generating per unit).


# Input file format:

# unused line -> can be used for description of the file
# list of source nodes names, splitted by " ", capacity and weight writen with "~" to node name
# list of drain nodes names, splitted by " ", capacity and weight writen with "~" to node name
# empty line
# list of edges (1 edge per line)-> format: 4 parameters splitted by " "
# "start node" "end node" "weight(must be int)" "capacity(must be int)"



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







# name of file with default graph
filename = 'hard_02.txt'
#filename = "medium_02_b.txt"

def readFile(inFile):
    # read input file and generate a graph from it
    # Input: infile (string) = path to the file
    # output matrix out:
    #    out[0] (int) = return value -> 0 = loaded correctly,
    #           1 = wrong numer of parameters of edge, 2 = capacity/weight is not a number
    #    out[1] (arr) = array descripting source and drain nodes (including capacity and weight)
    #    out[2] (nx.DiGraph()) = generated directed graph


    G = nx.DiGraph()
    with open(inFile) as Fin:
        Fin.readline() # ignore first line

        # read source and drain nodes
        src_drn = []
        for i in range (2): #repeat for source and drain nodes
            raw = Fin.readline().split() # read line
            capacity = {} #capacity of each source/drain   
            cost = {}    
            for i in range(len(raw)):
                sou = raw[i].split('~') # separate capacity and weight
                if len(sou)>=2:
                    raw[i] = "".join(sou[0])
                    try:
                        capacity[raw[i]] = int(sou[1])
                        if len(sou)>=3:
                            cost[raw[i]] = int(sou[2])
                        else:
                            cost[raw[i]] = 0
                    except ValueError: #capaacity / weight is not number
                        return [2]

                else: # default values
                    capacity[raw[i]] = np.inf
                    cost[raw[i]] = 0
                # ad node to graph
                G.add_node(raw[i])
            src_drn.append([raw,capacity,cost])



        # save graph edges
        for x in Fin: # for each edge
            edge = x.split()
            if len(edge) == 0:
                continue # empty line - skip
            if len(edge) == 4: # capacity and weight defined
                try:
                    # try convert to int
                    edge[2]=int(edge[2])
                    edge[3]=int(edge[3])
                except ValueError:
                    return [2]
                # add to graph
                G.add_edge(edge[0], edge[1], weight=edge[2], capacity=edge[3])


            elif len(edge) == 3: # only capacity defined
                try:
                    # try convert to int
                    edge[2]=int(edge[2])
                except ValueError:
                    return [2]
                # add to graph
                G.add_edge(edge[0], edge[1], weight=1, capacity=edge[2])
            else: # wrong number of parameters
                return [1]

    return [0,src_drn, G]

def writeFile(outFile,G,nodes,flowDict,flow):
    # save solution to file
    # inputs:
    #   outFile (string) = path to the out file
    #   G (nx.DiGraph()) = graph
    #   nodes (array of arrays of strings): nodes[0] = list of sources;  nodes[1] = list of drains
    #   flowDict (2D array int) = array of optimized flows
    #   flow: [max flow, cost of the flow] = parameters of the solution


    with open(outFile,'w') as Fout: #'W' == overwrite existing file
        Fout.write("Solution of max-flow min-cost problem: founded flow and its cost \n")
        Fout.write(str(flow[0])+" "+str(flow[1])+"\n")
        ret = ' '.join(nodes[0])
        Fout.write("names of source and drain nodes ('~' -> flow maximized)\n")
        Fout.write(ret+"\n")   #write sources
        ret = ' '.join(nodes[1])
        Fout.write(ret+"\n")   #write sinks
        Fout.write("Edges: (from node, to node, cost, used flow, flow maximized) \n")

        graph = [' '.join([u, v, str(d['weight']),str(flowDict[u][v]), str(bool(d['capacity']==flowDict[u][v]))]) for u, v, d in G.edges(data=True)]

        Fout.write('\n'.join(graph)) #write solution

def add_unique_node(G, prefix="node"):
    # find aviable name for new node
    # name is: prefix + min aviable number 
    #
    # inputs:
    #   G (nx.DiGraph()) = graph
    #   prefix (str) = prefered name
    # output: founded node name


    i = 0
    while True:
        name = f"{prefix}{i}" # create new name
        if name not in G: # if name aviable, return
            return name
        i += 1


def compute_max_flow(inFile, outFile):
    # Compute max flow min cost of the graph. Save solution and plot
    # Inputs:
    #   inFile (str) = path to the file with graph
    #   outFile (str) = path where to save solution


    graph = readFile(inFile) #import graph from file
    if graph[0]:
        print ("wrong input File")
        return  # wrong input file

    # imported graph:
    src_drn = graph[1]
    source = src_drn[0][0]
    drain = src_drn[1][0]
    G = graph[2]


    # create supersource to solve multiple sources/limited source capacity
    supersource = add_unique_node(G, prefix="supersource")  #'s_s'
    for i in source: # connect supersource to all sources
        G.add_edge(supersource, i, weight=src_drn[0][2][i], capacity= src_drn[0][1][i])

    # create superdrain
    superdrain = add_unique_node(G, prefix="superdrain")
    for i in drain: # connect all drains to superdrain
        G.add_edge(i,superdrain, weight=src_drn[1][2][i], capacity= src_drn[1][1][i])



    # compute optimal solution
    flowDict = nx.max_flow_min_cost(G,supersource,superdrain)
    flowCost = nx.cost_of_flow(G, flowDict)
    flow_total = sum(flowDict[supersource].values())

    # remove supersource and superdrain from the graph
    G.remove_node(supersource)
    G.remove_node(superdrain)




    ############################## plot solution ################################
    out_source = []
    out_drain = []
    # create colormap
    color_map = [[],{}]
    for node in G:
        color_map[1][node]='w' # make name of node white
        if node in source:
            color_map[0].append('green') # sources are green
            if src_drn[0][1][node]==int(flowDict[supersource][node]):
                color_map[1][node] = 'orange' # change node name color if full capacity is used
                out_source.append(node+'~')
            else:
                out_source.append(node)

        elif node in drain:
            color_map[0].append('red') # drains are red
            if src_drn[1][1][node]==int(flowDict[node][superdrain]):
                color_map[1][node] = 'cyan' #'orange' #'green' # change node name color if full capacity is used
                out_drain.append(node+'~')
            else:
                out_drain.append(node)
        else: 
            color_map[0].append('blue') # rest of nodes is blue

    # create label on the edge - (cost of the edge, used flow throught the edge)
    edge_labels = dict([((u, v,), (d['weight'],int(flowDict[u][v]))) for u, v, d in G.edges(data=True)])
    # change color of the edge to red if capacity is fully used
    edge_color = ['black' if d['capacity']>flowDict[u][v]  else 'red' for u, v, d in G.edges(data=True)]

    # graph layout
    #pos_lay = nx.spring_layout(G)
    pos_lay = nx.spring_layout(G,k=2)#, iterations=50)


    # print titles
    plt.title("Max-Flow of the graph: flow="+str(int(flow_total))+" cost="+str(int(flowCost))+
                 "\nedge:(cost, applied flow);\ncollored node name / red edge -> capacity reached")
    
    # draw graph
    nx.draw(G, pos=pos_lay, with_labels=False, node_color=color_map[0], edge_color=edge_color)
    nx.draw_networkx_edge_labels(G, pos=pos_lay, edge_labels=edge_labels)

    for node, (x, y) in pos_lay.items():
        plt.text(x, y, node, color=color_map[1].get(node, 'black'), 
             ha='center', va='center', fontsize=12, fontweight='bold')


    #plot graph
    plt.plot()
    plt.show()

    writeFile(outFile,G,[out_source,out_drain],flowDict,[flow_total,flowCost]) # save file


if __name__ == "__main__":

    # If file with graph is not defined, use example file
    if len(sys.argv)>1:
        inFile = sys.argv[1]
        #outFile = sys.argv[2]
    else:
        # Get directory of the current script
        script_dir = os.path.dirname(os.path.abspath(__file__))

        # Join with relative path to example file
        inFile = os.path.join(script_dir, "graphs", filename)

    
    # If solution file name is not defined create in same location as example file
    if len(sys.argv)>2:
        outFile = sys.argv[2]
    else:
        outFile = inFile[0:-4]+ "_solution.txt"
    
    compute_max_flow(inFile,outFile)