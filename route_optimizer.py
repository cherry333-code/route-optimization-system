def reconstruct_path(parent, start, end):
    path = []
    cur = end
    while cur != start:
        path.append(cur)
        cur = parent.get(cur)
        if cur is None:
            return []
    path.append(start)
    return path[::-1]
