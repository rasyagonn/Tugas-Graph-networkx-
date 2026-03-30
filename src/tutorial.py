from graph import (
    create_graph, 
    get_degree, 
    dfs_traversal, 
    bfs_traversal, 
    find_shortest_path, 
    visualize_graph

)

print("hasilnya : ")
edges = [
    (1, 2), (1, 3), (1, 4), (2, 5), (3, 5), 
    (4, 6), (5, 7), (6, 7), (7, 8), (8, 9), 
    (9, 10), (7, 10), (3, 8), (2, 9), (5, 10),
    (1, 10), (4, 8)
]

G = create_graph(edges)
print(f"1. Graf terbuat dengan {G.number_of_nodes()} simpul dan {G.number_of_edges()} sisi.")

simpul_pusat = 5
print(f"2. Derajat simpul {simpul_pusat}: {get_degree(G, simpul_pusat)}")

awal = 1
print(f"3. Urutan DFS dari simpul {awal}: {dfs_traversal(G, awal)}")
print(f"4. Urutan BFS dari simpul {awal}: {bfs_traversal(G, awal)}")

tujuan = 8
print(f"5. Jalur terpendek dari {awal} ke {tujuan}: {find_shortest_path(G, awal, tujuan)}")

print("6. visualisasi graf")
visualize_graph(G)