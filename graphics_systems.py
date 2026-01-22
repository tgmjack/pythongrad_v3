import pygame

class HUD:
    def __init__(self, screen ,   hud_height):
        self.width = screen.width
        self.height = screen.height - hud_height
        self.screen = screen
    def draw_hud(self):
        self.screen.draw_box(0,self.height , self.width , self.screen.height)


class Screen:
    def __init__(self , width, height):
        self.colours = self.define_colours()
        self.width = width
        self.height = height
        self.screen = self.create_screen(500, 500)
#        self.draw_circle(200 , 200 , 5 ,  5 , self.screen , self.colours["red"])

#    def draw_all_objects(self , screen ,  all_objects):
#        screen.screen.fill(self.colours["white"])
#        for obj in all_objects:
#            if isinstance(obj["object"] , Circle):
#                screen.draw_circle(*obj["object"].return_variables_for_drawing() , self.screen , obj["colour"] )
#            else:
#                print(type(obj["object"]))
#        pygame.display.update()
            
    def create_screen(self , screen_width , screen_height):
        pygame.display.set_caption('pythongrad 4')
        screen = pygame.display.set_mode((screen_width, screen_height))
        return screen
    
    def draw_a_line(self , screen , pos1 , pos2 , colour, thickness):
        print(colour)
        pygame.draw.line( screen.screen , self.define_colours()[colour] , pos1 , pos2 , thickness )

    def draw_box(self, x, y, width, height, surface=None, colour=None, thickness=0):
        """Draw a rectangle (box) on the given surface.

        x,y are the top-left coordinates. If surface is None the Screen.surface (self.screen) is used.
        colour defaults to black from the screen palette.
        thickness=0 fills the rectangle; >0 draws outline thickness.
        """
        if surface is None:
            surface = self.screen
        if colour is None:
            colour = self.colours.get("black", (0,0,0))
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(surface, colour, rect, thickness)

    def draw_circle(self , thingx,thingy, radius,  width , screen , colour):
        pygame.draw.circle(screen , colour,(thingx, thingy), radius, width)

    def define_colours(self):
        colours = {
            "light_grey": (228, 233, 229),
            "black": (0, 0, 0),
            "white": (255, 255, 255),
            "red": (200, 0, 0),
            "red2": (230, 10, 10),
            "bright_red": (255, 0, 0),
            "green": (0, 200, 0),
            "minegreen": (20, 255, 20),
            "bright_green": (0, 255, 0),
            "blue": (0, 0, 255),
            "grey": (169, 169, 169),
            "grey2": (180, 150, 165),
            "dark_grey": (99, 95, 95),
            "yellow": (246, 240, 55),
            "brown": (132, 92, 59),
            "orange": (255, 165, 0),
            "brown_hud": (135, 77, 64),
            "khaki": (195, 176, 145)
        }
        return colours

class Shape:
    def __init__(self , x , y):
        self.x = x
        self.y = y 

class Circle(Shape):
    def __init__(self , x , y , radius , thickness):
       super().__init__(x, y)
       self.radius =  radius
       self.thickness = thickness

    def return_variables_for_drawing(self):
        return self.x , self.y , self.radius , self.thickness
    def draw(self , screen):
        screen.draw_circle(self.x , self.y , self.radius, self.thickness , screen.screen , screen.colours["red"])
    
class Line(Shape):
    def __init__(self, x1,y1,x2,y2,thickness , colour = "red"):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.thickness = thickness
        self.colour = colour

    def draw(self , screen):

        screen.draw_a_line(screen , (self.x1 , self.y1) , (self.x2 , self.y2) , self.colour, self.thickness)
#        screen.draw_circle(self.x , self.y , self.body_radius, self.body_radius , screen.screen , screen.colours["red"])


class Box(Shape):
    def __init__(self, x, y, width, height, thickness=0, colour_name="black"):
        super().__init__(x, y)
        self.box_width = width
        self.box_height = height
        self.thickness = thickness
        self.colour_name = colour_name

    def return_variables_for_drawing(self):
        return self.x, self.y, self.box_width, self.box_height, self.thickness

    def draw(self, screen):
        colour = screen.colours.get(self.colour_name, screen.colours.get("black"))
        # use Screen.draw_box which expects surface optional; pass colour tuple
        screen.draw_box(self.x, self.y, self.box_width, self.box_height, surface=screen.screen, colour=colour, thickness=self.thickness)
    
