from collections import deque

adj = {}  # { vertex: [neighbors] }

# ── 1. Tambah Vertex ──────────────────────────────────────────────
def tambah_vertex():
    v = input("Nama vertex: ").strip()
    if v in adj:
        print(f"Vertex '{v}' sudah ada.")
    else:
        adj[v] = []
        print(f"Vertex '{v}' berhasil ditambahkan.")

# ── 2. Hapus Vertex ───────────────────────────────────────────────
def hapus_vertex():
    v = input("Nama vertex yang dihapus: ").strip()
    if v not in adj:
        print(f"Vertex '{v}' tidak ditemukan.")
        return
    del adj[v]
    for node in adj:
        if v in adj[node]:
            adj[node].remove(v)
    print(f"Vertex '{v}' beserta semua edge-nya berhasil dihapus.")

# ── 3. Tambah Edge ────────────────────────────────────────────────
def tambah_edge():
    u = input("Vertex asal  : ").strip()
    v = input("Vertex tujuan: ").strip()
    if u not in adj or v not in adj:
        print("Salah satu atau kedua vertex tidak ditemukan.")
        return
    if v in adj[u]:
        print(f"Edge '{u}' -- '{v}' sudah ada.")
        return
    adj[u].append(v)
    adj[v].append(u)  # undirected; hapus baris ini jika directed
    print(f"Edge '{u}' -- '{v}' berhasil ditambahkan.")

# ── 4. Hapus Edge ─────────────────────────────────────────────────
def hapus_edge():
    u = input("Vertex asal  : ").strip()
    v = input("Vertex tujuan: ").strip()
    if u not in adj or v not in adj:
        print("Salah satu atau kedua vertex tidak ditemukan.")
        return
    if v not in adj[u]:
        print(f"Edge '{u}' -- '{v}' tidak ditemukan.")
        return
    adj[u].remove(v)
    if u in adj[v]:
        adj[v].remove(u)
    print(f"Edge '{u}' -- '{v}' berhasil dihapus.")

# ── 5. Tampilkan Graph ────────────────────────────────────────────
def tampilkan_graph():
    if not adj:
        print("Graph kosong.")
        return

    vertices = sorted(adj.keys())
    n = len(vertices)
    idx = {v: i for i, v in enumerate(vertices)}

    # --- Adjacency List ---
    print("\n=== Adjacency List ===")
    for v in vertices:
        neighbors = ", ".join(adj[v]) if adj[v] else "-"
        print(f"  {v} -> {neighbors}")

    # --- Adjacency Matrix ---
    print("\n=== Adjacency Matrix ===")
    col_w = max(len(v) for v in vertices) + 2
    header = " " * col_w + "".join(v.ljust(col_w) for v in vertices)
    print(header)
    for u in vertices:
        row = u.ljust(col_w)
        for v in vertices:
            row += ("1" if v in adj[u] else "0").ljust(col_w)
        print(row)

# ── 6. DFS ────────────────────────────────────────────────────────
def _dfs(v, visited):
    visited.add(v)
    print(v, end=" ")
    for nb in adj[v]:
        if nb not in visited:
            _dfs(nb, visited)

def traversal_dfs():
    start = input("Mulai dari vertex: ").strip()
    if start not in adj:
        print(f"Vertex '{start}' tidak ditemukan.")
        return
    print(f"DFS dari '{start}': ", end="")
    _dfs(start, set())
    print()

# ── 7. BFS ────────────────────────────────────────────────────────
def traversal_bfs():
    start = input("Mulai dari vertex: ").strip()
    if start not in adj:
        print(f"Vertex '{start}' tidak ditemukan.")
        return
    visited = {start}
    queue = deque([start])
    print(f"BFS dari '{start}': ", end="")
    while queue:
        cur = queue.popleft()
        print(cur, end=" ")
        for nb in adj[cur]:
            if nb not in visited:
                visited.add(nb)
                queue.append(nb)
    print()

# ── Main Menu ─────────────────────────────────────────────────────
MENU = """
========== MENU GRAPH ==========
1. Tambah Vertex
2. Hapus Vertex
3. Tambah Edge
4. Hapus Edge
5. Tampilkan Graph
6. Traversal DFS
7. Traversal BFS
8. Quit
================================="""

ACTIONS = {
    "1": tambah_vertex,
    "2": hapus_vertex,
    "3": tambah_edge,
    "4": hapus_edge,
    "5": tampilkan_graph,
    "6": traversal_dfs,
    "7": traversal_bfs,
}

def main():
    while True:
        print(MENU)
        pilihan = input("Pilihan: ").strip()
        if pilihan == "8":
            print("Keluar dari program. Sampai jumpa!")
            break
        elif pilihan in ACTIONS:
            ACTIONS[pilihan]()
        else:
            print("Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    main()
