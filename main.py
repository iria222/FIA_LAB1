from drilling_problem import DrillingRobotProblem, parse_grid_from_file, generate_grid
from search import breadth_first_graph_search, astar_search, depth_first_graph_search
import sys
from pathlib import Path

def main():
        
    #A file with the grid is passed as a command line argument
    if len(sys.argv) > 1 and not is_int(sys.argv[1]):

        # Check arguments validity
        if not is_file_path_valid(sys.argv[1]):
            print("The file path is not valid. Please provide a valid .txt file path.")
            return
        
        
        if len(sys.argv) > 2:
            selected_alg = sys.argv[2]
            if not is_selected_alg_valid(selected_alg):
                return
        
        filename = sys.argv[1]
        grid, start, goal = parse_grid_from_file(filename)
        print_grid(grid, start, goal)
        problem = DrillingRobotProblem(grid=grid, start=start, goal=goal)
        
        if len(sys.argv) > 2:
            selected_alg = int(sys.argv[2])
        else:
            selected_alg = None

        test_algos(problem, selected_alg)

    elif len(sys.argv) > 1 and is_int(sys.argv[1]):
        if not is_selected_alg_valid(sys.argv[1]):
            return
        
        start = (0, 0, 0)  # (row, column, orientation)
        grid_sizes = [(3, 3), (5, 5), (7, 7), (9, 9)]  # Different grid sizes to test

        for size in grid_sizes:
            num_rows, num_cols = size
            print("\n" + "=" * 40 + "\n")
            print(f"TESTING ON {num_rows}x{num_cols} GRIDS")
            print("\n" + "=" * 40 + "\n")

            goal = (num_rows -1, num_cols -1, 8)
            for i in range(5):
                print(f"TEST {i+1}")
                grid = generate_grid(num_rows, num_cols)
                print_grid(grid, start, goal)
                problem = DrillingRobotProblem(grid=grid, start=start, goal=goal)
                test_algos(problem, int(sys.argv[1]))
            
            
    else:
        print("Please provide a valid command line argument.")
        print("Check the README for more information regarding the input format.")


def print_grid(grid, start, goal):
    print("Generated Grid:")
    for row in grid:
        print(row)
    print("Start:", start)
    print("Goal:", goal)
    print("\n" + "=" * 40 + "\n")

def is_selected_alg_valid(selected_alg):
    if not(is_int(selected_alg) and 4 > int(selected_alg) > 0):
        print("Invalid number provided. The appropiate inputs are:")
        print("1: to use BFS")
        print("2: to use DFS")
        print("3: to use A*")
        print("Nothing: to use all algorithms")
        return False
    return True

def is_int(val):
    try:
        val = int(val)
    except ValueError:
        return False
    return True

    
def is_file_path_valid(file_path):
    path = Path(file_path)
    return path.is_file() and path.suffix == ".txt"


def print_solution(result, algorithm_name, problem):
    print(f"Results using {algorithm_name.upper()}:")

    if result.solution is None:
        print("No solution found.")
        if result.last_node:
            print("Path to last examined node:")
            print_path(result.last_node, algorithm_name, problem)
    else:
        print("Solution found!\n")
        print_path(result.solution, algorithm_name, problem)

    print(f"Total number of items in explored list: {result.explored}")
    print(f"Total number of items in frontier: {result.frontier}")


def print_path(node, algorithm_name, problem):
    """Print the path in the required format: (d, g(n), op, [h(n),] S)"""
    path = node.path()

    for i, current_node in enumerate(path):
        if i == 0:
            # Starting node - no operator
            if algorithm_name.lower() == "astar_search":
                h_value = problem.h(current_node)
                print(
                    f"Node {i} (starting node): ({current_node.depth}, {current_node.path_cost}, None, {h_value}, {current_node.state})\n"
                )
            else:
                print(
                    f"Node {i} (starting node): ({current_node.depth}, {current_node.path_cost}, None, {current_node.state})\n"
                )
        else:
            # Show the operator that led to this node
            operator = current_node.action
            print(f"Operator {i}: {operator}")

            # Show the resulting node
            if algorithm_name.lower() == "astar_search":
                h_value = problem.h(current_node)
                if i == len(path) - 1:
                    print(
                        f"Node {i} (final node): ({current_node.depth}, {current_node.path_cost}, {operator}, {h_value}, {current_node.state})\n"
                    )
                else:
                    print(
                        f"Node {i}: ({current_node.depth}, {current_node.path_cost}, {operator}, {h_value}, {current_node.state})\n"
                    )
            else:
                if i == len(path) - 1:
                    print(
                        f"Node {i} (final node): ({current_node.depth}, {current_node.path_cost}, {operator}, {current_node.state})\n"
                    )
                else:
                    print(
                        f"Node {i}: ({current_node.depth}, {current_node.path_cost}, {operator}, {current_node.state})\n"
                    )


def test_algos(problem, selected_algo=None):
    algorithms = [breadth_first_graph_search, depth_first_graph_search, astar_search]
    # Runs a specific algorithm if selected
    if selected_algo:
        alg = algorithms[selected_algo - 1]
        result = alg(problem)
        print_solution(result, alg.__name__, problem)
        print("\n" + "=" * 40 + "\n")
        return
    
    # Runs all algorithms if no specific one is selected
    for alg in algorithms:
        result = alg(problem)
        print_solution(result, alg.__name__, problem)
        print("\n" + "=" * 40 + "\n")


if __name__ == "__main__":
    main()
