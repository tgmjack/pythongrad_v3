

from graphics_systems import *
from units import *
from game import *
from other_game_objects import *

pygame.init()
clock = pygame.time.Clock()
screen = Screen(500 ,  500)


NOT_DEAD = True
all_objects = []
all_units = []
obj_id = 0


waypoints = [
    GreenBox(400 , 150 , 10 , 10),
    GreenBox(450 , 450 , 10 , 10),
    GreenBox(150 , 400 , 10 , 10),
    GreenBox(250 , 250 , 10 , 10), 
]

all_objects.append({"id":obj_id , "object":Circle(200 , 200 , 5 , 5) , "colour":screen.colours["red"]})

def random_y_position(total_height , margin_top = 0 , margin_bottom = 0):
    y = 200 #random in inbetween margin_top and (total_height - margin_bottom) 
    return y


all_units.append(RifleMan(100 , 25 , 200 , random_y_position(screen.height) , 1 , 25 , 0 , "following waypoints"))

all_units.append(RifleMan(100 , 25 , 300 , random_y_position(screen.height) , 1 , 25 , 1 , "idle"))


all_units[0].target = waypoints # Position( waypoints[0].graphics_object.x , waypoints[0].graphics_object.y )


while NOT_DEAD:
    print("a")
    td = clock.tick(60) / 1000.0
#    screen.draw_all_objects(screen , all_objects)
    screen.screen.fill(screen.colours["white"])
    make_all_units_act(all_units , td)
    draw_all_units(all_units , screen)

    for waypoint in waypoints:
        waypoint.draw(screen)
    pygame.display.update()


    