#TASK 1

import random

func_blocks = [["ALU", 5, 5], ["Cache", 7, 4],
               ["Control Unit", 4, 4], ["Register File", 6, 6],
               ["Decoder", 5, 3], ["Floating Unit", 5, 5]]
interConnections = [["Register File", "ALU"],
                   ["Control Unit", "ALU"],
                   ["ALU", "Cache"],
                   ["Register File", "Floating Unit"],
                   ["Cache", "Decoder"],
                   ["Decoder", "Floating Unit"]]

def get_center(x, y, width, height):
    return x + width / 2, y + height / 2

def wiring_distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** (1 / 2)

def total_wiring_distance(chromosome):
    blocks = []
    for i in range(len(func_blocks)):
        blocks.append(func_blocks[i][0])
    total_length = 0
    for i in range(len(interConnections)):
        index1 = blocks.index(interConnections[i][0])
        index2 = blocks.index(interConnections[i][1])
        x1, y1 = chromosome[index1]
        width1, height1 = func_blocks[index1][1], func_blocks[index1][2]
        x2, y2 = chromosome[index2]
        width2, height2 = func_blocks[index2][1], func_blocks[index2][2]
        cx1, cy1 = get_center(x1, y1, width1, height1)
        cx2, cy2 = get_center(x2, y2, width2, height2)
        length = wiring_distance(cx1, cy1, cx2, cy2)
        total_length += length
    return total_length

def getting_min_max(chromosome):
    x_values = []
    y_values = []
    for i in range(len(chromosome)):
        x_values.append(chromosome[i][0])
        x_values.append(chromosome[i][0] + func_blocks[i][1])
        y_values.append(chromosome[i][1])
        y_values.append(chromosome[i][1] + func_blocks[i][2])
    min_x = min(x_values)
    min_y = min(y_values)
    max_x = max(x_values)
    max_y = max(y_values)
    return min_x, max_x, min_y, max_y

def bounding_area(chromosome):
    min_x, max_x, min_y, max_y = getting_min_max(chromosome)
    return (max_x - min_x) * (max_y - min_y)

def overlapping_number(chromosome):
    count = 0
    for i in range(len(chromosome)):
        x1, y1 = chromosome[i]
        width1, height1 = func_blocks[i][1], func_blocks[i][2]
        A_left = x1
        A_right = x1 + width1
        A_bottom = y1
        A_top = y1 + height1
        for j in range(i + 1, len(chromosome)):
            x2, y2 = chromosome[j]
            width2, height2 = func_blocks[j][1], func_blocks[j][2]
            B_left = x2
            B_right = x2 + width2
            B_bottom = y2
            B_top = y2 + height2
            if not (A_right <= B_left or A_left >= B_right or
                A_top <= B_bottom or A_bottom >= B_top):
                count += 1
    return count

def fitness_calc(chromosome):
    total_length = total_wiring_distance(chromosome)
    area = bounding_area(chromosome)
    overlap_count = overlapping_number(chromosome)
    alpha = 1000
    beta = 2
    gamma = 1
    fitness_value = -(alpha * overlap_count + beta * total_length + gamma * area)
    return fitness_value

def select_parents(population):
    parent1_index = random.randint(0, len(population) - 1)
    while True:
        parent2_index = random.randint(0, len(population) - 1)
        if parent1_index != parent2_index:
            break
    return population[parent1_index], population[parent2_index]

def crossover(population, grid):
    new_population = []
    for i in range(len(population) // 2 - 1):
        parent1, parent2 = select_parents(population)
        cross_point = random.randint(1, len(func_blocks) - 1)
        new_population.append(parent1[:cross_point] + parent2[cross_point:])
        new_population.append(parent2[:cross_point] + parent1[cross_point:])
    for i in range(len(new_population)):
        random_value = random.random()
        mutation_rate = random.uniform(0.05, 0.1)
        if random_value <= mutation_rate:
            index = random.randint(0, len(new_population[i]) - 1)
            x = random.randint(0, grid - func_blocks[index][1])
            y = random.randint(0, grid - func_blocks[index][2])
            new_population[i][index] = (x, y)
    fitness = []
    for i in range(len(population)):
        fitness.append(fitness_calc(population[i]))
    
    max_fitness = max(fitness)
    e_index1 = fitness.index(max_fitness)
    e_index2 = None
    max2 = float('-inf')
    for i in range(len(fitness)):
        if fitness[i] > max2 and i != e_index1:
            max2 = fitness[i]
            e_index2 = i
    random_value1 = random.randint(0, len(new_population))
    new_population.insert(random_value1, population[e_index1])
    random_value2 = random.randint(0, len(new_population))
    new_population.insert(random_value2, population[e_index2])
    return new_population

def population_generation(size, grid):
    population = []
    for i in range(size):
        chromosome = []
        for j in range(len(func_blocks)):
            x = random.randint(0, grid - func_blocks[j][1])
            y = random.randint(0, grid - func_blocks[j][2])
            chromosome.append((x, y))
        population.append(chromosome)
    fitness = []
    for i in range(size):
        fitness.append(fitness_calc(population[i]))
    best_fitness = max(fitness)
    best_chromosome_index = fitness.index(best_fitness)
    best_chromosome = population[best_chromosome_index]
    plateau_limit = 4
    plateau_count = 0
    gen_count = 0
    for i in range(1, 16):
        new_population = crossover(population, grid)
        fitness = []
        for j in range(len(new_population)):
            fitness.append(fitness_calc(new_population[j]))
        if max(fitness) == best_fitness:
            plateau_count += 1
            if plateau_count == plateau_limit:
                break
        else:
            plateau_count = 0
            best_fitness = max(fitness)
            best_chromosome_index = fitness.index(best_fitness)
            best_chromosome = new_population[best_chromosome_index]
            gen_count = i
        population = new_population
    print(f"Best Total Fitness Value: {best_fitness}")
    print("Total Wiring Length:", total_wiring_distance(best_chromosome))
    print("Bounding Box Area:", bounding_area(best_chromosome))
    print("Total Overlap Counts:", overlapping_number(best_chromosome))
    print("Best Chromosome:", best_chromosome)
grid = int(input("Enter the grid size: "))
if grid <= 0:
    print("Grid size must be a positive integer.")
population_generation(6, grid)
      



#TASK 2


import random

func_blocks = [["ALU", 5, 5], ["Cache", 7, 4],
               ["Control Unit", 4, 4], ["Register File", 6, 6],
               ["Decoder", 5, 3], ["Floating Unit", 5, 5]]
interConnections = [["Register File", "ALU"],
                   ["Control Unit", "ALU"],
                   ["ALU", "Cache"],
                   ["Register File", "Floating Unit"],
                   ["Cache", "Decoder"],
                   ["Decoder", "Floating Unit"]]

def get_center(x, y, width, height):
    return x + width / 2, y + height / 2

def wiring_distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** (1 / 2)

def total_wiring_distance(chromosome):
    blocks = []
    for i in range(len(func_blocks)):
        blocks.append(func_blocks[i][0])
    total_length = 0
    for i in range(len(interConnections)):
        index1 = blocks.index(interConnections[i][0])
        index2 = blocks.index(interConnections[i][1])
        x1, y1 = chromosome[index1]
        width1, height1 = func_blocks[index1][1], func_blocks[index1][2]
        x2, y2 = chromosome[index2]
        width2, height2 = func_blocks[index2][1], func_blocks[index2][2]
        cx1, cy1 = get_center(x1, y1, width1, height1)
        cx2, cy2 = get_center(x2, y2, width2, height2)
        length = wiring_distance(cx1, cy1, cx2, cy2)
        total_length += length
    return total_length

def getting_min_max(chromosome):
    x_values = []
    y_values = []
    for i in range(len(chromosome)):
        x_values.append(chromosome[i][0])
        x_values.append(chromosome[i][0] + func_blocks[i][1])
        y_values.append(chromosome[i][1])
        y_values.append(chromosome[i][1] + func_blocks[i][2])
    min_x = min(x_values)
    min_y = min(y_values)
    max_x = max(x_values)
    max_y = max(y_values)
    return min_x, max_x, min_y, max_y

def bounding_area(chromosome):
    min_x, max_x, min_y, max_y = getting_min_max(chromosome)
    return (max_x - min_x) * (max_y - min_y)

def overlapping_number(chromosome):
    count = 0
    for i in range(len(chromosome)):
        x1, y1 = chromosome[i]
        width1, height1 = func_blocks[i][1], func_blocks[i][2]
        A_left = x1
        A_right = x1 + width1
        A_bottom = y1
        A_top = y1 + height1
        for j in range(i + 1, len(chromosome)):
            x2, y2 = chromosome[j]
            width2, height2 = func_blocks[j][1], func_blocks[j][2]
            B_left = x2
            B_right = x2 + width2
            B_bottom = y2
            B_top = y2 + height2
            if not (A_right <= B_left or A_left >= B_right or
                A_top <= B_bottom or A_bottom >= B_top):
                count += 1
    return count

def fitness_calc(chromosome):
    total_length = total_wiring_distance(chromosome)
    area = bounding_area(chromosome)
    overlap_count = overlapping_number(chromosome)
    alpha = 1000
    beta = 2
    gamma = 1
    fitness_value = -(alpha * overlap_count + beta * total_length + gamma * area)
    return fitness_value

def select_parents(population):
    parent1_index = random.randint(0, len(population) - 1)
    while True:
        parent2_index = random.randint(0, len(population) - 1)
        if parent1_index != parent2_index:
            break
    return population[parent1_index], population[parent2_index]

def crossover(population, grid):
    new_population = []
    for i in range(len(population) // 2 - 1):
        parent1, parent2 = select_parents(population)
        while True:
            rand_cross_point1 = random.randint(1, len(func_blocks) - 1)
            rand_cross_point2 = random.randint(1, len(func_blocks) - 1)
            if rand_cross_point1 != rand_cross_point2:
                break
        cross_point1 = min(rand_cross_point1, rand_cross_point2)
        cross_point2 = max(rand_cross_point1, rand_cross_point2)
        new_population.append(parent1[:cross_point1] + parent2[cross_point1:cross_point2] + parent1[cross_point2:])
        new_population.append(parent2[:cross_point1] + parent1[cross_point1:cross_point2] + parent2[cross_point2:])
    for i in range(len(new_population)):
        random_value = random.random()
        mutation_rate = random.uniform(0.05, 0.1)
        if random_value <= mutation_rate:
            index = random.randint(0, len(new_population[i]) - 1)
            x = random.randint(0, grid - func_blocks[index][1])
            y = random.randint(0, grid - func_blocks[index][2])
            new_population[i][index] = (x, y)
    fitness = []
    for i in range(len(population)):
        fitness.append(fitness_calc(population[i]))
    
    max_fitness = max(fitness)
    e_index1 = fitness.index(max_fitness)
    e_index2 = None
    max2 = float('-inf')
    for i in range(len(fitness)):
        if fitness[i] > max2 and i != e_index1:
            max2 = fitness[i]
            e_index2 = i
    random_value1 = random.randint(0, len(new_population))
    new_population.insert(random_value1, population[e_index1])
    random_value2 = random.randint(0, len(new_population))
    new_population.insert(random_value2, population[e_index2])
    return new_population

def population_generation(size, grid):
    population = []
    for i in range(size):
        chromosome = []
        for j in range(len(func_blocks)):
            x = random.randint(0, grid - func_blocks[j][1])
            y = random.randint(0, grid - func_blocks[j][2])
            chromosome.append((x, y))
        population.append(chromosome)
    fitness = []
    for i in range(size):
        fitness.append(fitness_calc(population[i]))
    best_fitness = max(fitness)
    best_chromosome_index = fitness.index(best_fitness)
    best_chromosome = population[best_chromosome_index]
    plateau_limit = 4
    plateau_count = 0
    gen_count = 0
    for i in range(1, 16):
        new_population = crossover(population, grid)
        fitness = []
        for j in range(len(new_population)):
            fitness.append(fitness_calc(new_population[j]))
        if max(fitness) == best_fitness:
            plateau_count += 1
            if plateau_count == plateau_limit:
                break
        else:
            plateau_count = 0
            best_fitness = max(fitness)
            best_chromosome_index = fitness.index(best_fitness)
            best_chromosome = new_population[best_chromosome_index]
            gen_count = i
        population = new_population
    print(f"Best Total Fitness Value: {best_fitness}")
    print("Total Wiring Length:", total_wiring_distance(best_chromosome))
    print("Bounding Box Area:", bounding_area(best_chromosome))
    print("Total Overlap Counts:", overlapping_number(best_chromosome))
    print("Best Chromosome:", best_chromosome)
grid = int(input("Enter the grid size: "))
if grid <= 0:
    print("Grid size must be a positive integer.")
population_generation(6, grid)