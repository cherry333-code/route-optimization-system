class Graph:
    def __init__(self):
        self.graph = {}

    def add_stop(self, stop):
        if stop not in self.graph:
            self.graph[stop] = []

    def add_route(self, src, dest, time, mode):
        self.graph[src].append((dest, time, mode))
        self.graph[dest].append((src, time, mode))  # bidirectional
