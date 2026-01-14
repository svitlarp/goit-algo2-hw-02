# goit-algo2-hw-02
## Design and Analysis of Algorithms

#### Devide and Conquer <br />
**Task 1:** Function that finds the maximum and minimum elements in an array using the divide-and-conquer method.
- The function accepts an array of numbers of arbitrary length.
- A recursive approach is used.
- A tuple of values ​​(minimum, maximum) is returned.
- The complexity of the algorithm is O(n).

#### Greedy algorithms and dynamic programming <br />
**Task 2:** Optimizing the 3D printer queue
- The program groups models for simultaneous printing without exceeding the limits.
- Tasks with higher priority are executed first.
- The printing time of a group of models is calculated as the maximum time among the models in the group.
- The program handles all test scenarios:
    - tasks of the same priority
    - tasks of different priorities
    - printer limits exceeded
- The code uses dataclass for data structures.