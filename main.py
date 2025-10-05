# ------------------------------------------
# Project: Path Finder using Dijkstra's Algorithm
# Author: [Bhunesh]
# ------------------------------------------

import sys

def dijkstra(graph, start):
    dist = {vertex: float('inf') for vertex in graph}
    dist[start] = 0
    visited = set()
    previous = {vertex: None for vertex in graph}

    while len(visited) < len(graph):
        min_vertex = None
        min_distance = float('inf')
        for vertex in graph:
            if vertex not in visited and dist[vertex] < min_distance:
                min_distance = dist[vertex]
                min_vertex = vertex

        if min_vertex is None: 
            break

        visited.add(min_vertex)

        for neighbor, weight in graph[min_vertex].items():
            if neighbor not in visited:
                new_distance = dist[min_vertex] + weight
                if new_distance < dist[neighbor]:
                    dist[neighbor] = new_distance
                    previous[neighbor] = min_vertex

    return dist, previous


def build_graph():
    graph = {}
    n = int(input("Enter number of vertices: "))
    print("Enter vertex names (space separated):")
    vertices = input().split()
    for v in vertices:
        graph[v] = {}

    print("\nEnter edges in the format: u v w")
    print("Type 'done' when finished.")
    while True:
        line = input("Edge: ")
        if line.lower() == 'done':
            break
        try:
            u, v, w = line.split()
            w = int(w)
            if u in graph and v in graph:
                graph[u][v] = w
                graph[v][u] = w 
            else:
                print("Invalid vertex name.")
        except ValueError:
            print("Invalid input. Format should be: u v w")

    return graph


def reconstruct_path(previous, start, end):
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    if path[0] == start:
        return path
    else:
        return []


def main():
    print("=== PATH FINDER USING DIJKSTRA'S ALGORITHM ===\n")
    graph = build_graph()

    start = input("\nEnter start node: ")
    end = input("Enter end node: ")

    if start not in graph or end not in graph:
        print("Invalid start or end node.")
        sys.exit(1)

    dist, previous = dijkstra(graph, start)

    if dist[end] == float('inf'):
        print(f"\nNo path found from {start} to {end}.")
    else:
        path = reconstruct_path(previous, start, end)
        print(f"\nShortest distance from {start} to {end}: {dist[end]}")
        print("Path:", " -> ".join(path))


if __name__ == "__main__":
    main()
