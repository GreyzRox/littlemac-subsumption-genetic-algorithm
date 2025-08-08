import matplotlib.pyplot as plt
import csv

# Fichiers contenant les résultats
random_search_file = "randomsearch2_results.csv"
genetic_algo_file = "evaluation_results.csv"

# Lecture des données pour Random Search
random_evaluations = []
random_best_scores = []

try:
    with open(random_search_file, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            # Chaque ligne contient : trial, score, bestScore
            trial = int(row[0])
            best_score = float(row[2])
            random_evaluations.append(trial)
            random_best_scores.append(best_score)
except FileNotFoundError:
    print(f"Erreur : Le fichier '{random_search_file}' est introuvable.")
    exit(1)

# Lecture des données pour l'algorithme génétique
genetic_evaluations = []
genetic_best_scores = []

try:
    with open(genetic_algo_file, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            # Chaque ligne contient : evaluation, score, bestScore
            evaluation = int(row[0])
            best_score = float(row[2])
            genetic_evaluations.append(evaluation)
            genetic_best_scores.append(best_score)
except FileNotFoundError:
    print(f"Erreur : Le fichier '{genetic_algo_file}' est introuvable.")
    exit(1)

# Tracé du graphe
plt.figure(figsize=(12, 8))

# Courbe pour Random Search
plt.plot(random_evaluations, random_best_scores, marker="o", linestyle="-", color="b", label=f"Random Search (max: {max(random_best_scores):.6f})")

# Courbe pour l'algorithme génétique
plt.plot(genetic_evaluations, genetic_best_scores, marker="x", linestyle="--", color="r", label=f"Genetic Algorithm (max: {max(genetic_best_scores):.6f})")

# Configuration du graphe
plt.title("Évolution du meilleur score au fil des évaluations")
plt.xlabel("Évaluations")
plt.ylabel("Score du parent")
plt.grid(True)
plt.legend()

# Sauvegarde du graphe dans un fichier image
output_image = "comparison_results_plot.png"
plt.savefig(output_image)
print(f"Graphe sauvegardé sous '{output_image}'.")

# Affichage du graphe
plt.show()