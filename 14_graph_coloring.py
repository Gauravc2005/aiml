# 🔹 Input
V = int(input("Enter number of vertices: "))

print("Enter adjacency matrix row by row:")

graph = []
for i in range(V):
    row = list(map(int, input(f"Row {i}: ").split()))
    graph.append(row)

m = int(input("Enter number of colors: "))

# Function to check if safe
def is_safe(v, color, c):
    for i in range(V):
        if graph[v][i] == 1 and color[i] == c:
            return False
    return True


# Backtracking
def graph_coloring(color, v):
    if v == V:
        return True

    for c in range(1, m + 1):
        if is_safe(v, color, c):
            color[v] = c

            if graph_coloring(color, v + 1):
                return True

            color[v] = 0  # backtrack

    return False


# Initialize
color = [0] * V

if graph_coloring(color, 0):
    print("\nSolution exists:")
    for i in range(V):
        print(f"Vertex {i} -> Color {color[i]}")
else:
    print("\nNo solution exists")