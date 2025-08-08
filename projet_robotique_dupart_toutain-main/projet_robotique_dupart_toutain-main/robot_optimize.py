from robot import * 
import math

nb_robots = 0
debug = False

class Robot_player(Robot):

    team_name = "Optimizer"
    robot_id = -1
    iteration = 0
    param = []
    bestParam = []
    evaluations = 500 
    it_per_evaluation = 400
    trial = 0

    x_0 = 0
    y_0 = 0
    theta_0 = 0

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a",evaluations=0,it_per_evaluation=1500):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots+=1
        self.x_0 = x_0
        self.y_0 = y_0
        self.theta_0 = theta_0
        self.param = [1, 1, 1, 1, 1, 1, -1, -1]#[random.randint(-1, 1) for i in range(8)]
        self.evaluations = evaluations
        self.it_per_evaluation = it_per_evaluation
        self.score = 0
        super().__init__(x_0, y_0, theta_0, name=name, team=team)

    def reset(self):
        super().reset()

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):
        # Toutes les X itérations : le robot est remis à sa position initiale
        if self.iteration % self.it_per_evaluation == 0:
            if self.iteration > 0:
                # Afficher les informations actuelles
                print(f"Trial {self.trial}:")
                print(f"\tParameters           = {self.param}")
                print(f"\tTranslations         = {self.log_sum_of_translation}; Rotations = {self.log_sum_of_rotation}")
                print(f"\tDistance from origin = {math.sqrt((self.x - self.x_0)**2 + (self.y - self.y_0)**2)}")
                print(f"\tScore stratégie      = {self.score}")

                # Enregistrer les informations dans un fichier CSV
                with open("robot_optimize_results.csv", "a") as file:
                    file.write(f"{self.trial}, {self.param}, {self.log_sum_of_translation}, {self.log_sum_of_rotation}, {self.score}\n")

            # Réinitialiser les paramètres pour le prochain essai
            self.param = [1, 1, 1, 1, 1, 1, -1, -1]  # Exemple de réinitialisation
            self.trial += 1
            print(f"Trying strategy no. {self.trial}")
            self.iteration += 1
            self.score = 0
            return 0, 0, True  # Demander une réinitialisation

        # Fonction de contrôle (dépend des entrées sensorielles et des paramètres)
        translation = math.tanh(
            self.param[0] + self.param[1] * sensors[sensor_front_left] +
            self.param[2] * sensors[sensor_front] + self.param[3] * sensors[sensor_front_right]
        )
        rotation = math.tanh(
            self.param[4] + self.param[5] * sensors[sensor_front_left] +
            self.param[6] * sensors[sensor_front] + self.param[7] * sensors[sensor_front_right]
        )
        self.score += self.log_sum_of_translation * (self.it_per_evaluation - abs(self.log_sum_of_rotation))

        # Afficher des informations de débogage si activé
        if debug and self.iteration % 100 == 0:
            print(f"Robot {self.robot_id} (team {self.team_name}) at step {self.iteration}:")
            print("\tsensors (distance, max is 1.0)  =", sensors)
            print("\ttype (0:empty, 1:wall, 2:robot) =", sensor_view)
            print("\trobot's name (if relevant)      =", sensor_robot)
            print("\trobot's team (if relevant)      =", sensor_team)

        self.iteration += 1
        return translation, rotation, False
