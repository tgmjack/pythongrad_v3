from graphics_systems import Box

class Position:
    def __init__(self, x , y):
        self.x = x
        self.y = y


class GreenBox:
    def __init__(self , x , y , width , height):
        self.graphics_object = Box( x, y, width, height, 1, colour_name="green")
        self.x = x 
        self.y = y

    def draw(self, screen ):
        self.graphics_object.draw(screen)