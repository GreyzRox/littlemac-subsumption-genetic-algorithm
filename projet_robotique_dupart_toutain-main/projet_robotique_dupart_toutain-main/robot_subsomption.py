from robot import * 
import robot_straight_line, robot_braitenberg_loveBot, robot_braitenberg_avoider, robot_braitenberg_hateWall

nb_robots = 0
debug = True

class Robot_player(Robot):

    team_name = "Subsumption"
    robot_id = -1
    iteration = 0
    

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a"):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots += 1
        super().__init__(x_0, y_0, theta_0, name=name, team=team)

        # Créer des instances des robots loveBot et avoider
        self.loveBot = robot_braitenberg_loveBot.Robot_player(x_0, y_0, theta_0)
        self.avoider = robot_braitenberg_avoider.Robot_player(x_0, y_0, theta_0)

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):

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

        if debug:
            if self.iteration % 100 == 0:
                print("Robot", self.robot_id, " (team " + str(self.team_name) + ")", "at step", self.iteration, ":")
                print("\tsensors (distance, max is 1.0)  =", sensors)
                print("\t\tsensors to wall  =", sensor_to_wall)
                print("\t\tsensors to robot =", sensor_to_robot)
                print("\ttype (0:empty, 1:wall, 2:robot) =", sensor_view)
                print("\trobot's name (if relevant)      =", sensor_robot)
                print("\trobot's team (if relevant)      =", sensor_team)

        translation, rotation = self.compute_behavior(sensors, sensor_view, robot_detected)

        self.iteration += 1
        return translation, rotation, False

    def compute_behavior(self, sensors, sensor_view, robot_detected):
        if robot_detected:
            translation, rotation, _ = self.loveBot.step(sensors, sensor_view)
        else:
            translation, rotation, _ = self.avoider.step(sensors, sensor_view)
        return translation, rotation
