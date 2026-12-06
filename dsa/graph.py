
from __future__ import annotations

from dsa.dynamic_array import DynamicArray
from dsa.hashmap import ChainingHashMap
from dsa.queue import CircularQueue
from dsa.stack import Stack


def to_networkx(graph):
    import networkx as nx

    result = nx.DiGraph() if graph.directed else nx.Graph()
    result.add_nodes_from(graph.nodes())
    result.add_edges_from(graph.edges())
    return result


class Graph:

    def __init__(self, directed=False):
        self.directed = directed
        self._adjacent = ChainingHashMap()
        self._order = DynamicArray()
        self._position = ChainingHashMap()

    def add_node(self, node):
        if node not in self._adjacent:
            self._adjacent[node] = DynamicArray()
            self._position[node] = len(self._order)
            self._order.append(node)

    def add_edge(self, source, target):
        self.add_node(source)
        self.add_node(target)

        if target not in self._adjacent[source]:
            self._adjacent[source].append(target)

        if not self.directed:
            if source not in self._adjacent[target]:
                self._adjacent[target].append(source)

    def neighbours(self, node):
        if node not in self._adjacent:
            raise KeyError(node)

        result = []

        for neighbour in self._adjacent[node]:
            result.append(neighbour)

        return result

    def has_edge(self, source, target):
        if source not in self._adjacent:
            raise KeyError(source)

        return target in self._adjacent[source]

    def nodes(self):
        result = []

        for node in self._order:
            result.append(node)

        return result

    def edges(self):
        result = []

        for source in self._order:
            for target in self._adjacent[source]:
                if self.directed:
                    result.append((source, target))
                elif self._position[source] <= self._position[target]:
                    result.append((source, target))

        return result

    def degree(self, node):
        if node not in self._adjacent:
            raise KeyError(node)

        return len(self._adjacent[node])

    def __len__(self):
        return len(self._adjacent)

    def __contains__(self, node):
        return node in self._adjacent

    def __repr__(self):
        kind = "directed" if self.directed else "undirected"
        return f"Graph({kind}, {len(self._adjacent)} nodes)"


class MatrixGraph:

    def __init__(self, directed=False):
        self.directed = directed
        self._index = ChainingHashMap()
        self._order = DynamicArray()
        self._matrix = DynamicArray()

    def add_node(self, node):
        if node not in self._index:
            index = len(self._order)

            self._index[node] = index
            self._order.append(node)

            for row in self._matrix:
                row.append(False)

            new_row = DynamicArray()

            for i in range(index + 1):
                new_row.append(False)

            self._matrix.append(new_row)

    def add_edge(self, source, target):
        self.add_node(source)
        self.add_node(target)

        i = self._index[source]
        j = self._index[target]

        self._matrix[i][j] = True

        if not self.directed:
            self._matrix[j][i] = True

    def neighbours(self, node):
        if node not in self._index:
            raise KeyError(node)

        result = []
        index = self._index[node]

        for i in range(len(self._order)):
            if self._matrix[index][i]:
                result.append(self._order[i])

        return result

    def has_edge(self, source, target):
        if source not in self._index:
            raise KeyError(source)

        if target not in self._index:
            raise KeyError(target)

        i = self._index[source]
        j = self._index[target]

        return self._matrix[i][j]

    def nodes(self):
        result = []

        for node in self._order:
            result.append(node)

        return result

    def edges(self):
        result = []
        n = len(self._order)

        for i in range(n):
            for j in range(n):
                if self._matrix[i][j]:
                    if self.directed or i <= j:
                        result.append((self._order[i], self._order[j]))

        return result

    def degree(self, node):
        if node not in self._index:
            raise KeyError(node)

        index = self._index[node]
        count = 0

        for i in range(len(self._order)):
            if self._matrix[index][i]:
                count += 1

        return count

    def __len__(self):
        return len(self._order)

    def __contains__(self, node):
        return node in self._index

    def __repr__(self):
        kind = "directed" if self.directed else "undirected"
        return f"MatrixGraph({kind}, {len(self._order)} nodes)"


def bfs(graph, start):
    if start not in graph:
        raise KeyError(start)

    visited = ChainingHashMap()
    queue = CircularQueue()
    result = []

    visited[start] = True
    queue.enqueue(start)

    while len(queue) > 0:
        node = queue.dequeue()
        result.append(node)

        for neighbour in graph.neighbours(node):
            if neighbour not in visited:
                visited[neighbour] = True
                queue.enqueue(neighbour)

    return result


def dfs(graph, start):
    if start not in graph:
        raise KeyError(start)

    visited = ChainingHashMap()
    result = []

    def visit(node):
        visited[node] = True
        result.append(node)

        for neighbour in graph.neighbours(node):
            if neighbour not in visited:
                visit(neighbour)

    visit(start)

    return result


def dfs_iterative(graph, start):
    if start not in graph:
        raise KeyError(start)

    visited = ChainingHashMap()
    stack = Stack()
    result = []

    stack.push(start)

    while len(stack) > 0:
        node = stack.pop()

        if node not in visited:
            visited[node] = True
            result.append(node)

            neighbours = graph.neighbours(node)

            for i in range(len(neighbours) - 1, -1, -1):
                if neighbours[i] not in visited:
                    stack.push(neighbours[i])

    return result


def shortest_path_unweighted(graph, start, goal):
    if start not in graph:
        raise KeyError(start)

    if goal not in graph:
        raise KeyError(goal)

    visited = ChainingHashMap()
    parent = ChainingHashMap()
    queue = CircularQueue()

    visited[start] = True
    parent[start] = None
    queue.enqueue(start)

    while len(queue) > 0:
        node = queue.dequeue()

        if node == goal:
            path = []
            current = goal

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path

        for neighbour in graph.neighbours(node):
            if neighbour not in visited:
                visited[neighbour] = True
                parent[neighbour] = node
                queue.enqueue(neighbour)

    return None


def connected_components(graph):
    if graph.directed:
        raise ValueError("Graph must be undirected")

    visited = ChainingHashMap()
    components = []

    for start in graph.nodes():
        if start not in visited:
            component = []
            queue = CircularQueue()

            visited[start] = True
            queue.enqueue(start)

            while len(queue) > 0:
                node = queue.dequeue()
                component.append(node)

                for neighbour in graph.neighbours(node):
                    if neighbour not in visited:
                        visited[neighbour] = True
                        queue.enqueue(neighbour)

            components.append(component)

    return components


def has_cycle(graph):
    visited = ChainingHashMap()

    if graph.directed:
        active = ChainingHashMap()

        def visit(node):
            visited[node] = True
            active[node] = True

            for neighbour in graph.neighbours(node):
                if neighbour in active:
                    return True

                if neighbour not in visited:
                    if visit(neighbour):
                        return True

            del active[node]
            return False

        for node in graph.nodes():
            if node not in visited:
                if visit(node):
                    return True

        return False

    def visit(node, parent):
        visited[node] = True

        for neighbour in graph.neighbours(node):
            if neighbour not in visited:
                if visit(neighbour, node):
                    return True
            elif neighbour != parent:
                return True

        return False

    for node in graph.nodes():
        if node not in visited:
            if visit(node, None):
                return True

    return False


def topological_sort(graph):
    if not graph.directed:
        raise ValueError("Graph must be directed")

    indegree = ChainingHashMap()

    for node in graph.nodes():
        indegree[node] = 0

    for node in graph.nodes():
        for neighbour in graph.neighbours(node):
            indegree[neighbour] += 1

    queue = CircularQueue()

    for node in graph.nodes():
        if indegree[node] == 0:
            queue.enqueue(node)

    result = []

    while len(queue) > 0:
        node = queue.dequeue()
        result.append(node)

        for neighbour in graph.neighbours(node):
            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:
                queue.enqueue(neighbour)

    if len(result) != len(graph):
        return None

    return result
