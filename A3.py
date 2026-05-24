#Task 01

def gene_sequence(input31, output31):
    with open(input31, "r") as infile:
        n_pool = infile.readline().strip().split(",")
        target_gene = infile.readline().strip()
        sid = list(map(int, infile.readline().strip().split()))
        no_adversial_search = ""
        if len(sid) < len(target_gene):
            no_adversial_search = "Target Gene length should be smaller than or equal to SID length."
        sid_weight = sid[len(sid) - len(target_gene):]

        def utility_func(target_gene, sid_weight, gene):
            N = max(len(gene), len(target_gene))
            utility_score = 0
            for i in range(N):
                if i < len(sid_weight):
                    weight = sid_weight[i]
                else:
                    weight = 1
                if i < len(gene):
                    gene_nucleotide = ord(gene[i])
                else:
                    gene_nucleotide = 0
                if i < len(target_gene):
                    target_nucleotide = ord(target_gene[i])
                else:
                    target_nucleotide = 0
                utility_score -= weight * abs(gene_nucleotide - target_nucleotide)
            return utility_score

        def a_b_pruning(n_pool, target_gene, sid_weight, gene, perspective, alpha, beta):
            if len(n_pool) == 0:
                return utility_func(target_gene, sid_weight, gene), gene
            if perspective == "Agent1":
                max_value = float("-inf")
                best_gene = ""
                i = 0
                while i < len(n_pool):
                    new_gene = gene + n_pool[i]
                    remaining_pool = []
                    j = 0
                    while j < len(n_pool):
                        if j != i:
                            remaining_pool.append(n_pool[j])
                        j += 1
                    i += 1
                    utility_score, apparent_gene = a_b_pruning(remaining_pool, target_gene, sid_weight, new_gene, "Agent2", alpha, beta)
                    if utility_score > max_value:
                        max_value = utility_score
                        best_gene = apparent_gene
                    alpha = max(alpha, utility_score)
                    if beta <= alpha:
                        break
                return max_value, best_gene
            elif perspective == "Agent2":
                min_value = float("inf")
                best_gene = ""
                i = 0
                while i < len(n_pool):
                    new_gene = gene + n_pool[i]
                    remaining_pool = []
                    j = 0
                    while j < len(n_pool):
                        if j != i:
                            remaining_pool.append(n_pool[j])
                        j += 1
                    i += 1
                    utility_score, apparent_gene = a_b_pruning(remaining_pool, target_gene, sid_weight, new_gene, "Agent1", alpha, beta)
                    if utility_score < min_value:
                        min_value = utility_score
                        best_gene = apparent_gene
                    beta = min(beta, utility_score)
                    if beta <= alpha:
                        break
                return min_value, best_gene
            
        perspective = "Agent1"
        alpha = float("-inf")
        beta = float("inf")
        gene = ""
        utility_score, best_gene = a_b_pruning(n_pool, target_gene, sid_weight, gene, perspective, alpha, beta)
        with open(output31, "w") as outfile:
            if len(no_adversial_search) > 0:
                outfile.write(f"{no_adversial_search}")
            else:
                outfile.write(f"Best gene sequence generated: {best_gene}\n")
                outfile.write(f"Utility score: {utility_score}")

input31 = "input31.txt"
output31 = "output31.txt"
gene_sequence(input31, output31)



#Task 02

def gene_sequence(input32, output32):
    with open(input32, "r") as infile:
        n_pool = infile.readline().strip().split(",")
        target_gene = infile.readline().strip()
        sid = list(map(int, infile.readline().strip().split()))
        no_adversial_search = ""
        if len(sid) < len(target_gene):
            no_adversial_search = "Target Gene length should be smaller than or equal to SID length."
        sid_weight = sid[len(sid) - len(target_gene):]
        special_n_pool = []
        for i in n_pool:
            special_n_pool.append(i)
        special_n_pool.append("S")
        special_sid = sid[0] * 10 + sid[1]

        def utility_func(target_gene, sid_weight, gene, flag):
            N = max(len(gene), len(target_gene))
            utility_score = 0
            for i in range(N):
                if i < len(sid_weight) and flag == False:
                    weight = sid_weight[i]
                elif i < len(sid_weight) and flag == True:
                    weight = sid_weight[i] * (special_sid / 100)
                else:
                    weight = 1
                if i < len(gene):
                    gene_nucleotide = ord(gene[i])
                else:
                    gene_nucleotide = 0
                if i < len(target_gene):
                    target_nucleotide = ord(target_gene[i])
                else:
                    target_nucleotide = 0
                utility_score -= weight * abs(gene_nucleotide - target_nucleotide)

            return utility_score

        def a_b_pruning(n_pool, target_gene, sid_weight, gene, perspective, alpha, beta, flag):
            if len(n_pool) == 0:
                return utility_func(target_gene, sid_weight, gene, flag), gene
            if perspective == "Agent1":
                max_value = float("-inf")
                best_gene = ""
                i = 0
                while i < len(n_pool):
                    if n_pool[i] == "S":
                        flag = True
                    new_gene = gene + n_pool[i]
                    remaining_pool = []
                    j = 0
                    while j < len(n_pool):
                        if j != i:
                            remaining_pool.append(n_pool[j])
                        j += 1
                    i += 1
                    utility_score, apparent_gene = a_b_pruning(remaining_pool, target_gene, sid_weight, new_gene, "Agent2", alpha, beta, flag)
                    if utility_score > max_value:
                        max_value = utility_score
                        best_gene = apparent_gene
                    alpha = max(alpha, utility_score)
                    if beta <= alpha:
                        break
                return max_value, best_gene
            elif perspective == "Agent2":
                min_value = float("inf")
                best_gene = ""
                i = 0
                while i < len(n_pool):
                    new_gene = gene + n_pool[i]
                    remaining_pool = []
                    j = 0
                    while j < len(n_pool):
                        if j != i:
                            remaining_pool.append(n_pool[j])
                        j += 1
                    i += 1
                    utility_score, apparent_gene = a_b_pruning(remaining_pool, target_gene, sid_weight, new_gene, "Agent1", alpha, beta, flag)
                    if utility_score < min_value:
                        min_value = utility_score
                        best_gene = apparent_gene
                    beta = min(beta, utility_score)
                    if beta <= alpha:
                        break
                return min_value, best_gene
            
        perspective = "Agent1"
        alpha = float("-inf")
        beta = float("inf")
        gene = ""
        flag = False
        utility_score, best_gene = a_b_pruning(n_pool, target_gene, sid_weight, gene, perspective, alpha, beta, flag)
        special_utility_score, special_best_gene = a_b_pruning(special_n_pool, target_gene, sid_weight, gene, perspective, alpha, beta, flag)
        with open(output32, "w") as outfile:
            if len(no_adversial_search) > 0:
                outfile.write(f"{no_adversial_search}")
            else:
                if special_utility_score > utility_score:
                    outfile.write(f"Yes\n")
                else:
                    outfile.write(f"No\n")
                outfile.write(f"With special nucleotide\n")
                outfile.write(f"Best gene sequence generated: {special_best_gene},\n")
                outfile.write(f"Utility score: {special_utility_score}")

input32 = "input32.txt"
output32 = "output32.txt"
gene_sequence(input32, output32)