from robot import * 
import math

nb_robots = 0
debug = False

class Robot_player(Robot):

    team_name = "random_search2"
    robot_id = -1
    iteration = 0
    param = []
    bestParam = []
    evaluations = 10
    it_per_evaluation = 400
    trial = 0
    bestScore = float('-inf')  # Initialiser avec un score très bas
    bestTrial = -1  # Initialiser avec un numéro d'évaluation invalide
    finished = False  # Nouveau drapeau pour indiquer que l'évaluation est terminée
    it_meme_strategie = 1

    x_0 = 0
    y_0 = 0
    theta_0 = 0

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a", evaluations=10, it_per_evaluation=400):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots+=1
        self.x_0 = x_0
        self.y_0 = y_0
        self.theta_0 = theta_0
        self.param = [random.randint(-1, 1) for i in range(8)]
        self.evaluations = evaluations
        self.it_per_evaluation = it_per_evaluation
        self.score = 0
        super().__init__(x_0, y_0, theta_0, name=name, team=team)
        print(f"Robot initialized with evaluations={self.evaluations}, it_per_evaluation={self.it_per_evaluation}")

    def reset(self):
        super().reset()
        self.theta = math.radians(self.theta_0)
        #print(f"Reset to random rotation: theta={self.theta_0}°")

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):
        if self.trial >= self.evaluations:
            if not self.finished: 
                print("Nombre maximum de stratégies évaluées atteint.")
                print(f"Meilleur score trouvé : {self.bestScore}")
                print(f"Paramètres associés : {self.bestParam}")
                print(f"Numéro d'évaluation : {self.bestTrial}")
                self.finished = True
            return 0, 0, True

        # toutes les X itérations: le robot est remis à sa position initiale de l'arène avec une orientation aléatoire
        if self.iteration % self.it_per_evaluation == 0 and self.iteration < self.it_per_evaluation * self.evaluations * 3:
            print(f"Writing to file at iteration {self.iteration}, trial {self.trial}")
            with open("randomsearch2_results.csv", "a") as file:
                file.write(f"{self.trial}, {self.score}, {self.bestScore}\n")
            print ("\tparameters           =",self.param)
            print ("\ttranslations         =",self.log_sum_of_translation,"; rotations =",self.log_sum_of_rotation)
            print ("\tdistance from origin =",math.sqrt((self.x-self.x_0)**2+(self.y-self.y_0)**2))
            print ("\tscore stratégie      =", self.score)

            # Vérifie si le score actuel est le meilleur
            if self.score > self.bestScore:
                self.bestScore = self.score
                self.bestParam = self.param[:]
                self.bestTrial = self.trial
                print(f"New best strategy found! Score: {self.bestScore}, Parameters: {self.bestParam}, Trial: {self.bestTrial}")

            if self.it_meme_strategie <= 3:
                if self.it_meme_strategie == 1:
                    self.param = [random.randint(-1, 1) for i in range(8)]
                print(f"Trying strategy no. {self.trial}, Iteration no. {self.it_meme_strategie}")
                print(f"Debug: trial={self.trial}, it_meme_strategie={self.it_meme_strategie}, iteration={self.iteration}")
                self.iteration += 1
                self.it_meme_strategie += 1
                self.score = 0
                self.theta_0 = random.randint(0, 359)
                return 0, 0, True  # Demande un reset
            else:
                self.trial += 1
                self.it_meme_strategie = 1
                print(f"Switching to next trial. trial={self.trial}, it_meme_strategie={self.it_meme_strategie}, iteration={self.iteration}")
                return 0, 0, True  # Demande un reset

        if self.iteration > self.it_per_evaluation * self.evaluations * 3:
            if self.iteration % 1000 == 0:
                self.iteration += 1
                self.param = self.bestParam[:]
                print("reset to best parameters")
                return 0,0,True

        # fonction de contrôle (qui dépend des entrées sensorielles, et des paramètres)
        translation = math.tanh ( self.param[0] + self.param[1] * sensors[sensor_front_left] + self.param[2] * sensors[sensor_front] + self.param[3] * sensors[sensor_front_right] )
        rotation = math.tanh ( self.param[4] + self.param[5] * sensors[sensor_front_left] + self.param[6] * sensors[sensor_front] + self.param[7] * sensors[sensor_front_right] )
        self.score += self.log_sum_of_translation*((self.it_per_evaluation)-abs(self.log_sum_of_rotation))
        
        if debug == True:
            if self.iteration % 100 == 0:
                print ("Robot",self.robot_id," (team "+str(self.team_name)+")","at step",self.iteration,":")
                print ("\tsensors (distance, max is 1.0)  =",sensors)
                print ("\ttype (0:empty, 1:wall, 2:robot) =",sensor_view)
                print ("\trobot's name (if relevant)      =",sensor_robot)
                print ("\trobot's team (if relevant)      =",sensor_team)

        self.iteration = self.iteration + 1        

        return translation, rotation, False
