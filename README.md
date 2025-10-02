## Authors
Iria Janeiro Pazos
Laura González Lemos

## Executing instructions
### For testing the three algorithms on random matrixes of different sizes
Run 'python main.py selected_algorithm'

Where selected_algorithm is an integer between 1 and 3:
- 1: the Breadth First Search algorithm is selected.
- 2: the Depth First Search algorithm is selected.
- 3: the A* algorithm is selected.

### For testing the three algorithms on a specific problem
Run 'python main.py file_path'

Where file_path is the path of a txt file in which:
- The first line indicates the size of the map (rows, columns)
- The following lines represent the map configuration.
- The last two lines indicate the initial and final position and orientation respectively.

### For testing one algorithm on a specific problem
Run 'python main.py file_path selected_algorithm'

