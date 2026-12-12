from fractions import Fraction as F
import networkx as nx
count=0
for q in range(2,33):
    for J in (2,3,4,7): # J=2j, fixed physical shell
        L=q*J; K=L+2*(q-1)
        G=nx.Graph()
        for N in (L,K):
            G.add_nodes_from((N,i) for i in range(N+1))
            G.add_edges_from(((N,i),(N,i+q)) for i in range(N-q+1))
        for r in range(1,q):
            G.add_edge((L,r),(K,r-1))
            G.add_edge((L,L-r),(K,K-r+1))
        cycles=nx.cycle_basis(G)
        assert len(cycles)==q-1
        for cyc in cycles:
            p=[(F(N,2*q)+F(1,2),-F(N,2*q)+F(i,q)) for N,i in cyc]
            area=abs(sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]+p[:1])))/2
            assert area==J*F(q-1,q)
            assert len(cyc)==2*J+2
            count+=1
        assert F(K-L,2*q)==F(q-1,q)
print('PASS: 124 graphs;',count,'exact cycle area and length checks each')
for q in (2,4,8,16,32):
    print(q,q-1,F(q-1,q),4*F(q-1,q))
