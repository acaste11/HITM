from collections import defaultdict

num_steps = int(input("Enter number of steps: "))
num_prereqs = int(input("Enter number or prerequisites: "))
num_constraints = int(input("Enter number of constraints: "))
ultimate_origin = input("Enter origin: ").strip()
ultimate_destination = input("Enter destination").strip()

def build_segments(num_steps, num_prereqs, num_constraints):
    segments = []

    for step in range(num_steps):
        origin = input("Add origin: ").strip()
        destination = input("Add step destination: ").strip()

        segment = [origin, destination]

        for prereq in range(num_prereqs):
            probability_prereq = input(f"Enter probability of prereq{prereq + 1}: ")
            segment.append(probability_prereq)

        for constraint in range(num_constraints):
            probability_constraint = input(f"Enter probability of constraint {constraint + 1}: ")
            segment.append(probability_constraint)

        segments.append(segment)
    return segments

segments = build_segments(num_steps, num_prereqs, num_constraints)
print("\nSegments created:")
for seg in segments:
    print(seg)

# Function to find possibility for a segment
def calculate_possibility(probabilities, num_prereqs, num_constraints):
    #total = num_prereqs + num_constraints
    results = []

    for i in range(num_prereqs):
        results.append(float(probabilities[i]))

    for j in range(num_constraints):
        index = num_prereqs + j
        results.append(1 - float(probabilities[index]))

    return min(results)

# Make a dictionary to store the possibilities for each segment
possibilities = {
    (row[0], row[1]): calculate_possibility(row[2:], num_prereqs, num_constraints)
    for row in segments
}

# Print segment possibilities
for (start, end), possibility in possibilities.items():
    print(f"Segment {start}-{end}: Poss = {possibility}")

# Make a graph from the segments
graph = defaultdict(list)
for start, end, *probs in segments:
    graph[start].append(end)
print("\nGraph adjacency list: ")
for k, v in graph.items():
    print(k, "->", v)

# Function to find all paths using Depth-First Search
def find_all_paths(graph, current_node, end, path=None):
    if path is None:
        path = []
    path = path + [current_node]
    # Check if reached the end node
    if current_node == end:
        return [path]
    # Check if the current node is a dead end
    if current_node not in graph:
        return []
    paths = []
    for node in graph[current_node]:
        if node not in path:  # Make sure not to revisit nodes
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

# Function to find possibility of a path
def calculate_path_possibility(path, possibilities):
    try:
        return min(possibilities[(path[i], path[i+1])] for i in range(len(path) - 1))
    except KeyError as e:
        print(f"Missing segment: {e}")
        return None

# Define start and end nodes
start_node = input("Enter start node: ").strip()
end_node = input("Enter end node: ").strip()

# Find all paths from start to end
all_paths = find_all_paths(graph, start_node, end_node)

# Find possibilities for all paths saved in a tuple
path_possibilities = {
    tuple(path): calculate_path_possibility(path, possibilities)
    for path in all_paths
}

# Filter out paths that couldn't be calculated because of missing segments
path_possibilities = {path: poss for path, poss in path_possibilities.items() if poss is not None}

# Print path possibilities
for path, possibility in path_possibilities.items():
    print(f"Possibility of Path {'-'.join(path)}: {possibility}")

# Find the best path
best_path = None
if path_possibilities:
    best_path = max(path_possibilities, key=path_possibilities.get)
    print(f"Choosing Path {'-'.join(best_path)} with Possibility {path_possibilities[best_path]}")
else:
    print("No valid paths found")

# Function to find additional paths from middle nodes
def find_additional_paths(graph, end, best_path):
    additional_paths = []
    for node in best_path[1:-1]:  # Middle nodes
        paths = find_all_paths(graph, node, end)
        additional_paths.extend(paths)
    return additional_paths

# Find additional paths if there are any
best_additional_path = None
if path_possibilities:
    #visited = set(best_path)

    additional_paths = find_additional_paths(graph, end_node, best_path)

    additional_path_possibilities = {
        tuple(path): calculate_path_possibility(path, possibilities)
        for path in additional_paths
    }

    # Filter out paths that couldn't be calculated due to missing segments
    additional_path_possibilities = {path: poss for path, poss in additional_path_possibilities.items() if poss is not None}

    # Print additional path possibilities
    for path, possibility in additional_path_possibilities.items():
        print(f"Possibility of Path {'-'.join(path)}: {possibility}")

    if additional_path_possibilities:
        best_additional_path = max(additional_path_possibilities, key=additional_path_possibilities.get)
        print(f"Choosing Path {'-'.join(best_additional_path)} with Possibility {additional_path_possibilities[best_additional_path]}")
    else:
        print("No valid additional paths found")

# Print the full chosen path
if best_additional_path:
    pivot = best_additional_path[0] #node where the additional path starts
    pivot_index = best_path.index(pivot) #where that node appears in best_path
    full_path = best_path[:pivot_index] + best_additional_path
    print(f"Full chosen path: {'-'.join(full_path)}")
elif best_path:
    print(f"Full chosen path: {'-'.join(best_path)}")
else:
    print("No valid path found")