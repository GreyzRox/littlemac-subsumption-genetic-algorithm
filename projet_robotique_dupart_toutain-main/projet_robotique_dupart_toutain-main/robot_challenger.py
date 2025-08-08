# Projet "robotique" IA&Jeux 2025
#
# Binome:
#  Prénom Nom No_étudiant/e : GUILLAUME DUPART 28710554
#  Prénom Nom No_étudiant/e : YANIS TOUTAIN 21137104
#
# check robot.py for sensor naming convention
# all sensor and motor value are normalized (from 0.0 to 1.0 for sensors, -1.0 to +1.0 for motors)

from robot import * 
import math

nb_robots = 0

class Robot_player(Robot):

    team_name = "LittleMac"  # vous pouvez modifier le nom de votre équipe
    robot_id = -1             # ne pas modifier. Permet de connaitre le numéro de votre robot.
    memory = 0                # vous n'avez le droit qu'a une case mémoire qui doit être obligatoirement un entier
    prev_x = 0
    prev_y = 0

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a"):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots+=1
        super().__init__(x_0, y_0, theta_0, name="Robot "+str(self.robot_id), team=self.team_name)

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):
        #translation = sensors[sensor_front]
        #rotation = 1.0 * sensors[sensor_front_left] - 1.0 * sensors[sensor_front_right] + (random.random()-0.5)*0.1
        #return translation, rotation, False

        sensor_to_wall = []
        sensor_to_robot = []
        robot_detected = False
        

        for i in range(0, 8):
            if sensor_view[i] == 1:
                sensor_to_wall.append(sensors[i])
                sensor_to_robot.append(1.0)
            elif sensor_view[i] == 2:
                sensor_to_wall.append(1.0)
                sensor_to_robot.append(sensors[i])
                robot_detected = True  # Un robot est détecté
            else:
                sensor_to_wall.append(1.0)
                sensor_to_robot.append(1.0)

        if robot_detected and sensor_team[sensor_front] != self.team_name and sensor_team[sensor_front_left] != self.team_name and sensor_team[sensor_front_right] != self.team_name and sensor_team[sensor_left] != self.team_name and sensor_team[sensor_right] != self.team_name:
#STRATEGIE POURSUITE
            translation = sensors[sensor_front]*1
            rotation = (
                (1 - sensor_to_robot[sensor_front_left]) * 1 + 
                (1 - sensor_to_robot[sensor_left]) * 1 +
                (1 - sensor_to_robot[sensor_right]) * -1 +    
                (1 - sensor_to_robot[sensor_front_right]) * -1)            

        if sensors[sensor_front] < 0.2 or sensors[sensor_front_left] < 0.2 or sensors[sensor_front_right] < 0.2: 
# STRATEGIE MARCHE ARRIERE
            translation = sensors[sensor_front]*-1
            rotation = random.randint(-1, 1)

        if sensors[sensor_rear] < 0.2:
# STRATEGIE MARCHE AVANT
            translation = sensors[sensor_front]*1
            rotation = random.randint(-1, 1)
# STRATEGIE ROTATE
        if sensors[sensor_left] < 0.2 or sensors[sensor_front_left] < 0.2:
            translation = sensors[sensor_front]*1
            rotation = (1-sensors[sensor_front_left])*-1 + \
            (1-sensors[sensor_front_right])*1 + \
            (1-sensors[sensor_front])*1 + random.randint(-1, 1)

# STRATEGIE AVOIDER MUR
        if self.memory % 2 == 0:
            bruit = random.randint(-1,1)//5
        else:
            bruit = abs(random.randint(-1,1)//5)
        force_d = 1/float(sensors[sensor_front_right] + sensors[sensor_right] + sensors[sensor_rear_right])
        force_g = -1/float(sensors[sensor_front_left] + sensors[sensor_left] + sensors[sensor_rear_left])


        translation = sensors[sensor_front] * 1
        rotation = math.tanh(
            force_d + force_g - bruit
        )
        
# STRATEGIE FUITE
        if robot_detected and sensor_team[sensor_rear] != self.team_name and sensor_team[sensor_rear_left] != self.team_name and sensor_team[sensor_rear_right] != self.team_name :
            self.memory += 1
            if self.memory % 20 == 0:
                translation = sensors[sensor_front]*1
                rotation = -1
            else:
                if self.memory % 2 == 0:
                    bruit = random.randint(-1,1)//5
                else:
                    bruit = abs(random.randint(-1,1)//5)
                force_d = 1/float(sensors[sensor_front_right] + sensors[sensor_right] + sensors[sensor_rear_right])
                force_g = -1/float(sensors[sensor_front_left] + sensors[sensor_left] + sensors[sensor_rear_left])


                translation = sensors[sensor_front] * 1
                rotation = math.tanh(
                    force_d + force_g - bruit
                )
        return translation, rotation, False



