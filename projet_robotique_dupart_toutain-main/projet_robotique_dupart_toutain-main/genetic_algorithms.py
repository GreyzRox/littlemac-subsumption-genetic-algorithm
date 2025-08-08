from robot import *
import math
import random

nb_robots = 0
debug = False

class Robot_player(Robot):
    team_name = "genetic1"
    robot_id = -1
    iteration = 0
    param = []              # Liste des parents (mu = 5)
    enfant = []             # Enfants + parents à chaque trial
    children_scores = []    # Score des enfants et parents
    evaluations = 500
    it_per_evaluation = 400
    trial = 0
    bestScore = float('-inf')
    bestTrial = -1
    finished = False
    it_meme_strategie = 1

    mu = 10
    la = 100

    x_0 = 0
    y_0 = 0
    theta_0 = 0

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a", evaluations=500, it_per_evaluation=400):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots += 1

        self.x_0 = x_0
        self.y_0 = y_0
        self.theta_0 = theta_0
        self.evaluations = evaluations
        self.it_per_evaluation = it_per_evaluation

        self.param = [[random.randint(-1, 1) for _ in range(8)] for _ in range(self.mu)]
        self.enfant = self.bitflip(self.param)
        self.children_scores = []

        print(f"\n=== NEW TRIAL {self.trial} ===")
        for i, p in enumerate(self.param):
            print(f"Parent {i}: {p}")

        self.score = 0
        self.param_current, _ = self.enfant[0]
        super().__init__(x_0, y_0, theta_0, name=name, team=team)

    def reset(self):
        super().reset()
        self.theta = math.radians(self.theta_0)

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):
        total_individus = self.mu + self.la

        if self.trial >= self.evaluations:
            if not self.finished:
                self.finished = True
            return 0, 0, True

        if self.iteration % self.it_per_evaluation == 0:

            if self.it_meme_strategie > 1 and self.score > self.bestScore:
                print(f"[BEST] Score: {self.score}, Params: {self.param_current}, Trial: {self.trial}")
                with open("evaluation_results.csv", "a") as file:
                    file.write(f"{self.trial},{self.score}\n")
                with open("best_params.txt", "a") as file:
                    file.write(f"{self.trial},{self.param_current}\n")
                self.bestScore = self.score
                self.bestTrial = self.trial

            self.children_scores.append((self.score, self.param_current[:]))

            if self.it_meme_strategie <= total_individus:
                if self.it_meme_strategie == 1:
                    self.enfant = self.bitflip(self.param)
                self.param_current, parent_source = self.enfant[self.it_meme_strategie - 1]
                print(f"Trial {self.trial}: Current parameters = {self.param_current} (from Parent {parent_source})")
                self.it_meme_strategie += 1
            else:
                self.children_scores.sort(reverse=True, key=lambda x: x[0])
                self.param = [x[1] for x in self.children_scores[:self.mu]]
                self.children_scores = []

                self.trial += 1
                self.it_meme_strategie = 1
                self.enfant = self.bitflip(self.param)

                print(f"\n=== NEW TRIAL {self.trial} ===")
                for i, p in enumerate(self.param):
                    print(f"Parent {i}: {p}")

            self.iteration += 1
            self.score = 0
            self.theta_0 = random.randint(0, 359)
            return 0, 0, True

        # Évaluation avec les paramètres actuels
        translation = math.tanh(
            self.param_current[0] + self.param_current[1] * sensors[sensor_front_left] +
            self.param_current[2] * sensors[sensor_front] + self.param_current[3] * sensors[sensor_front_right]
        )
        rotation = math.tanh(
            self.param_current[4] + self.param_current[5] * sensors[sensor_front_left] +
            self.param_current[6] * sensors[sensor_front] + self.param_current[7] * sensors[sensor_front_right]
        )
        self.score += self.log_sum_of_translation * (self.it_per_evaluation - abs(self.log_sum_of_rotation))

        if debug and self.iteration % 100 == 0:
            print(f"Robot {self.robot_id} (team {self.team_name}) at step {self.iteration}:")
            print("\tsensors =", sensors)
            print("\tsensor_view =", sensor_view)

        self.iteration += 1
        return translation, rotation, False

    def bitflip(self, parents):
        enfants = []
        # Inclure les parents eux-mêmes
        for i, parent in enumerate(parents):
            enfants.append((parent[:], i))
        # Générer les mutations
        for _ in range(self.la):
            parent_index = random.randint(0, len(parents) - 1)
            parent = parents[parent_index]
            child = parent[:]
            index = random.randint(0, len(child) - 1)
            old_val = child[index]
            new_val = random.choice([-1, 0, 1])
            while new_val == old_val:
                new_val = random.choice([-1, 0, 1])
            child[index] = new_val
            enfants.append((child, parent_index))
        return enfants
