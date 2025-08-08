# Configuration file.

import arenas

# general -- first three parameters can be overwritten with command-line arguments (cf. "python tetracomposibot.py --help")

display_mode = 0
arena = 1
position = False 
max_iterations = 501 #401*500

# affichage

display_welcome_message = False
verbose_minimal_progress = True # display iterations
display_robot_stats = False
display_team_stats = False
display_tournament_results = False
display_time_stats = True

# initialization : create and place robots at initial positions (returns a list containing the robots)

import sys
import os
sys.path.append(os.path.dirname(__file__))  # Ensure the current directory is in the Python path
import robot_dumb, robot_braitenberg_avoider, robot_braitenberg_loveWall,robot_braitenberg_hateWall, robot_braitenberg_loveBot,robot_braitenberg_hateBot, robot_challenger, robot_champion, robot_straight_line, robot_subsomption

def initialize_robots(arena_size=-1, particle_box=-1): # particle_box: size of the robot enclosed in a square
    x_center = arena_size // 2 - particle_box / 2
    y_center = arena_size // 2 - particle_box / 2
    robots = []
    #robots.append(robot_subsomption.Robot_player(5, 10, 0, name="My Robot", team="Subsumption"))
    robots.append(robot_braitenberg_avoider.Robot_player(5, 20, 0, name="My Robot", team="B"))
    robots.append(robot_braitenberg_avoider.Robot_player(7, 25, 0, name="My Robot", team="B"))
    robots.append(robot_braitenberg_avoider.Robot_player(7, 15, 0, name="My Robot", team="B"))
    #robots.append(robot_braitenberg_loveBot.Robot_player(5, 30, 4, name="My Robot", team="A"))
    #robots.append(robot_braitenberg_avoider.Robot_player(7, 35, 4, name="My Robot", team="B"))
    #robots.append(robot_braitenberg_loveBot.Robot_player(5, 40, 4, name="My Robot", team="A"))
    robots.append(robot_subsomption.Robot_player(7, 45, 0, name="My Robot", team="Subsumption"))

    return robots
