from units import *


def make_all_units_act(all_units , td):
    for a in all_units:
        if isinstance(a , Unit):
            a.act(td , all_units)
            
def draw_all_units(all_units , screen):
    for a in all_units:
        if isinstance(a , Unit):
            print("draw")
            a.draw(screen)


