#PART 1
import numpy as np
import heapq

def path_finding(input1, output1):

    with open(input1, "r") as infile:
        height, width = map(int, infile.readline().split())
        start_x, start_y = map(int, infile.readline().split())
        end_x, end_y = map(int, infile.readline().split())
        field = np.array(([[None]*width]*height))
        for i in range(height):
            field[i] = list(infile.readline().strip())

        def M_heuristic(position_x, position_y):
            return abs(position_x - end_x) + abs(position_y - end_y)
        
        directions = ["U", "D", "L", "R"]
        x_change = [-1, 1, 0, 0]
        y_change = [0, 0, -1, 1]
        
        position_x = start_x
        position_y = start_y
        p_queue = []
        cost = 0
        path = ""
        total_cost_priority = M_heuristic(position_x, position_y) + cost
        heapq.heappush(p_queue, (total_cost_priority, position_x, position_y, cost, path))
        visited = np.array(([[False]*width]*height))

    with open(output1, "w") as outfile:
        while p_queue:
            total_cost_priority, position_x, position_y, cost, path = heapq.heappop(p_queue)
            if visited[position_x][position_y] == True:
                continue
            visited[position_x][position_y] = True
            if visited[end_x][end_y] == True:
                outfile.write(str(cost) + "\n")
                outfile.write(path)
                break
            for i in range(len(directions)):
                new_x, new_y = position_x + x_change[i], position_y + y_change[i]
                if 0 <= new_x < height and 0 <= new_y < width:
                    if field[new_x][new_y] == "0" and visited[new_x][new_y] == False:
                        total_cost_priority = M_heuristic(new_x, new_y) + cost
                        heapq.heappush(p_queue, (total_cost_priority, new_x, new_y, cost + 1, path + directions[i]))
        if visited[end_x][end_y] == False:
            outfile.write("-1")
input1 = "input1.txt"
output1 = "output1.txt"
path_finding(input1, output1)



#PART 2
from queue import Queue
def check_admissibility(input2, output2):
    with open(input2, "r") as infile:
        vertices, edges = map(int, infile.readline().split())
        i_vertex, g_vertex = map(int, infile.readline().split())
        heuristic_list=[]
        for j in range(vertices + 1):
            heuristic_list.append(None)
        adjacency_list = []
        for k in range(vertices + 1):
            adjacency_list.append([])
        for l in range(1, vertices + 1):
            vertice, heuristic = map(int, infile.readline().split())
            heuristic_list[vertice] = heuristic
        for m in range(1, edges + 1):
            u_node, v_node = map(int, infile.readline().split())
            adjacency_list[u_node].append(v_node)
            adjacency_list[v_node].append(u_node)
        distance = []
        for o in range(vertices + 1):
            distance.append(None)
        queue = Queue()
        distance[g_vertex] = 0
        queue.put(g_vertex)
        while not queue.empty():
            node = queue.get()
            for i in adjacency_list[node]:
                if distance[i] == None:
                    distance[i] = distance[node] + 1
                    queue.put(i)

        inadmissible_vertices = []
        for v in range(1, vertices + 1):
            if distance[v] != None:
                if heuristic_list[v] > distance[v]:
                    inadmissible_vertices.append(str(v))
            else:
                inadmissible_vertices.append(str(v))

    with open(output2, "w") as outfile:
        if len(inadmissible_vertices) >= 1:
            outfile.write("0\n")
            for i in inadmissible_vertices:
                outfile.write(i + " ")
        else:
            outfile.write("1")

input2 = "input2.txt"
output2 = "output2.txt"
check_admissibility(input2, output2)