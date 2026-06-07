"""Reference solution: 2-approximate vertex cover."""


def approx_vertex_cover(n, edges):
    cover = set()
    for u, v in edges:
        if u in cover or v in cover:
            continue  # edge already covered
        cover.add(u)
        cover.add(v)
    return cover
