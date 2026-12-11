from fractions import Fraction as F
import networkx as nx
for L in range(3,101):
    G=nx.Graph()
    for K in (L,L+2):
        G.add_nodes_from((K,i) for i in range(K+1))
        G.add_edges_from(((K,i),(K,i+2)) for i in range(K-1))
    G.add_edges_from([((L,1),(L+2,0)),((L,L-1),(L+2,L+2))])
    cycles=nx.cycle_basis(G)
    assert len(cycles)==int(L%2==0)
    if cycles:
        assert len(cycles[0])==L+2
        # ascending lower shell, up upper boundary, descending upper shell, down lower boundary
        path=[(L,i) for i in range(1,L,2)]+[(L+2,i) for i in range(L+2,-1,-2)]
        path.append(path[0])
        dm=[]
        for (K,i),(Q,j) in zip(path,path[1:]):
            dm.append((-F(Q,4)+F(j,2))-(-F(K,4)+F(i,2)))
        assert sum(dm)==0
        assert len(dm)==L+2
        assert sum(dm[k] for k,((K,i),(Q,j)) in enumerate(zip(path,path[1:])) if K==Q)==-2
    # all native weights are positive, hence product phase zero
    for K in (L,L+2):
        for i in range(K-1):
            assert F((K-i)*(i+2),4)>0
    assert F(L+1,4)>0
print('PASS: 98 adjacent shell graphs, 49 cycles, 49 acyclic; 49 loop charge checks')
# full graph, no extra cross-shell edges
G=nx.Graph()
for L in range(3,103):
    G.add_nodes_from((L,i) for i in range(L+1))
    G.add_edges_from(((L,i),(L,i+2)) for i in range(L-1))
    if L<=100:
        G.add_edges_from([((L,1),(L+2,0)),((L,L-1),(L+2,L+2))])
assert len(nx.cycle_basis(G))==49
print('Full graph:',G.number_of_nodes(),G.number_of_edges(),nx.number_connected_components(G),'components; 49 independent cycles')
