from graphics_systems import Circle , Line
import math
from other_game_objects import Position
import random

default_looking_position = Position( 99999 , 99999 )




class Unit:
    def __init__(self , health , speed , x , y , damage , maximum_attack_range , behaviour):
        self.health = health
        self.speed = speed
        self.x = x
        self.y = y
        self.damage = damage
        self.body_radius = 5
        self.drawing_parts = Circle(self.x , self.y , self.body_radius , self.body_radius)
        self.target = default_looking_position
        self.behaviour = behaviour
        self.looking_angle = 0
        self.maximum_attack_range = maximum_attack_range
    
    def move_1_frame(self , pos_to_move_to_x , pos_to_move_to_y):
        self.x = pos_to_move_to_x
        self.y = pos_to_move_to_y

    def check_for_enemies_in_range(self , all_units):
        for unit in all_units:
            if unit.faction != self.faction:
                dx = unit.x - self.x
                dy = unit.y - self.y
                distance = (dx**2 + dy**2)**0.5
                if distance <= self.maximum_attack_range:
                    self.target = unit
                    self.behaviour = "shooting"
                    return

    def choose_new_behaviour(self , all_units):
        if self.behaviour == "following waypoints":
            self.target = self.target[1:]
            return
        
        self.behaviour = "idle"
        if self.behaviour == "idle":
            self.check_for_enemies_in_range(all_units)

    def get_this_target(self):
        if type(self.target) != type([0,0]):
            target = self.target
        else:
            if len(self.target) == 0:
                target = None
            else:
                target = self.target[0]
        return target 

    def move(self , td , all_units):
        
        target = self.get_this_target()
        total_movement = self.speed * td
        dx = target.x - self.x
        dy = target.y - self.y

        angle = math.atan2(dy , dx)

        self.x += total_movement * math.cos(angle)
        self.y += total_movement * math.sin(angle)
        
        if ( total_movement > self.get_distance_to_target() ):
            self.choose_new_behaviour(all_units)

        print(self.x , self.y)

    def act(self , td , all_units):
        target = self.get_this_target()
        if target is None:
            self.choose_new_behaviour(all_units)
        if self.is_this_unit_walking():
            self.move(td , all_units)
        elif self.is_this_unit_shooting():
            self.shoot()
        elif self.is_this_unit_idle():
            self.choose_new_behaviour(all_units)

    def draw(self, screen ):
        for drawing_part in self.get_drawing_parts():
            drawing_part.draw(screen)

    def get_distance_to_target(self):
        target = self.target[0]
        dx = target.x - self.x
        dy = target.y - self.y
        return (dx**2 + dy**2)**0.5
    
    def is_this_unit_walking(self):
        if self.behaviour == "following waypoints":
            return True
        return False
    def is_this_unit_shooting(self):
        if self.behaviour == "shooting":
            return True
        return False
    def is_this_unit_idle(self):
        if self.behaviour == "idle":
            return True
        return False
   

class RifleMan(Unit):
    def __init__(self , health , speed , x , y , damage , maximum_attack_range , faction, behaviour):
        super().__init__(health, speed , x , y , damage , maximum_attack_range , behaviour)
        self.forearm_length = 10
        self.upper_arm_length = 10
        self.faction = faction
        self.rifle_length = 11
        self.animation_ticker = 0
        self.animation_ticker_change = 1
        self.arm_swaying_animation_length = 200
        self.max_extra_angle_rotation_when_swaying_arms = 1
        self.drawing_parts = self.get_drawing_parts()

    def get_angle_between_this_unit_and_target(self):
        target = self.target
        dx = target.x - self.x
        dy = target.y - self.y
        self.looking_angle = math.atan2(dy , dx)
        return self.looking_angle

    def animation_arm_extra_movement_angles(self):
        if self.behaviour == "following waypoints":
            self.animation_ticker += self.animation_ticker_change
            if self.animation_ticker > self.arm_swaying_animation_length/2:
                animation_loop_percent_complete = self.animation_ticker / ((self.arm_swaying_animation_length/2) - (self.animation_ticker / self.arm_swaying_animation_length))
                extra_angle_both_elbows = animation_loop_percent_complete * self.max_extra_angle_rotation_when_swaying_arms
                extra_right_elbow_angle = -animation_loop_percent_complete * self.max_extra_angle_rotation_when_swaying_arms * 0.2
            else:
                animation_loop_percent_complete = self.animation_ticker / (self.arm_swaying_animation_length/2)
                extra_angle_both_elbows = animation_loop_percent_complete * self.max_extra_angle_rotation_when_swaying_arms
                extra_right_elbow_angle = -animation_loop_percent_complete * self.max_extra_angle_rotation_when_swaying_arms * 0.2

            if self.animation_ticker > self.arm_swaying_animation_length/2:
                self.animation_ticker_change = -1
            elif self.animation_ticker < 0:
                self.animation_ticker_change = 1


        elif self.behaviour == "idle":
            extra_angle_both_elbows = 0.7
            extra_right_elbow_angle = 0.0

        elif self.behaviour == "shooting":
            looking_angle = self.get_angle_between_this_unit_and_target()
            extra_angle_both_elbows = looking_angle + 1.2
            extra_right_elbow_angle = looking_angle - 0.5
        

        return extra_angle_both_elbows , extra_right_elbow_angle

    def get_body_edge_offset_for_shoulders(self , left_or_right_arm , x_or_y , looking_angle):
        print(x_or_y)

        body_radius = self.body_radius - 1
        direction = 1 if left_or_right_arm == "right" else -1

        if x_or_y == "x":
            return direction * ( body_radius * math.cos(looking_angle + (math.pi / 2)))
        elif x_or_y == "y":
            return direction * ( body_radius * math.sin(looking_angle + (math.pi / 2)))


        raise Exception("not propperly defined task ")
    
    def shoot(self):
        pass
    

    def get_left_hand_angle_offset(self):
        return 0.6

    def get_right_hand_angle_offset(self):
        return self.animation_arm_extra_movement_angles()[1]
        
    
    def get_forearm_end_position(self , looking_angle, upper_arm , left_or_right_arm):

        if "right" == left_or_right_arm:
            offset = self.get_right_hand_angle_offset()
        elif "left" == left_or_right_arm:
            offset = self.get_left_hand_angle_offset()

        upper_arm_end_x = upper_arm.x2
        upper_arm_end_y = upper_arm.y2

        forearm_end_x = upper_arm_end_x + (self.forearm_length * math.cos(looking_angle+offset))
        forearm_end_y = upper_arm_end_y + (self.forearm_length * math.sin(looking_angle+offset))

        return (forearm_end_x , forearm_end_y)

    def get_rifle(self, left_forearm , right_forearm , angle_between_hands):
        if self.is_this_unit_shooting():
            angle_between_this_unit_and_enemy = self.get_angle_between_this_unit_and_target()
            rifle_end_point_x = right_forearm.x2 + (self.rifle_length * math.cos(angle_between_this_unit_and_enemy))
            rifle_end_point_y = right_forearm.y2 + (self.rifle_length * math.sin(angle_between_this_unit_and_enemy))
        else:
            rifle_end_point_x = left_forearm.x2 + (self.rifle_length * math.cos(angle_between_hands))
            rifle_end_point_y = left_forearm.y2 + (self.rifle_length * math.sin(angle_between_hands))
        rifle = Line( right_forearm.x2 , right_forearm.y2 , rifle_end_point_x , rifle_end_point_y , 2 , "black")
        return rifle
    
    def get_angle_from_right_hand_to_left(self , right_hand_x , right_hand_y , left_hand_x , left_hand_y):
        dx = left_hand_x - right_hand_x
        dy = left_hand_y - right_hand_y
        angle_between_hands = math.atan2(dy , dx)
        return angle_between_hands


    def calculate_arm_and_rifle_positions(self , target):
        

        extra_both_elbows , extra_angle_right_elbow = self.animation_arm_extra_movement_angles()

        if self.is_this_unit_walking():
            
            dx = target.x - self.x
            dy = target.y - self.y
            self.looking_angle = math.atan2(dy , dx)
            
        right_elbow_angle = self.looking_angle+ 2.3 - extra_both_elbows + extra_angle_right_elbow
        left_elbow_angle = self.looking_angle - 0.3 - extra_both_elbows

        left_arm_x1 = self.x+self.get_body_edge_offset_for_shoulders("left" , "x" , self.looking_angle)
        left_arm_y1 = self.y+self.get_body_edge_offset_for_shoulders("left" , "y" , self.looking_angle)
        left_arm_x2 = (self.x+(self.upper_arm_length * math.cos(left_elbow_angle)))+self.get_body_edge_offset_for_shoulders("left" , "x" , self.looking_angle)
        left_arm_y2 = (self.y+(self.upper_arm_length * math.sin(left_elbow_angle)))+self.get_body_edge_offset_for_shoulders("left" , "y" , self.looking_angle)

        right_arm_x1 = self.x+self.get_body_edge_offset_for_shoulders("right" , "x" , self.looking_angle)
        right_arm_y1 = self.y+self.get_body_edge_offset_for_shoulders("right" , "y" , self.looking_angle)
        right_arm_x2 = (self.x+(self.upper_arm_length * math.cos(right_elbow_angle)))+self.get_body_edge_offset_for_shoulders("right" , "x" , self.looking_angle)
        right_arm_y2 = (self.y+(self.upper_arm_length * math.sin(right_elbow_angle)))+self.get_body_edge_offset_for_shoulders("right" , "y" , self.looking_angle)

        left_upper_arm = Line( left_arm_x1 , left_arm_y1 , left_arm_x2 , left_arm_y2 , 2)
        right_upper_arm = Line( right_arm_x1, right_arm_y1 , right_arm_x2 , right_arm_y2  , 2)




        if self.is_this_unit_shooting():

            right_forearm_end = self.get_forearm_end_position(self.looking_angle , right_upper_arm , "right")
            right_forearm = Line(right_upper_arm.x2 , right_upper_arm.y2 , right_forearm_end[0] , right_forearm_end[1] , 2)

            left_forearm = None
            angle_between_hands = None
            rifle = self.get_rifle(left_forearm , right_forearm , angle_between_hands)

            left_forearm_end = self.get_forearm_end_position(self.looking_angle , left_upper_arm , "left")
            left_forearm = Line(left_upper_arm.x2 , left_upper_arm.y2 , left_forearm_end[0] , left_forearm_end[1] , 2)

        else:
            left_forearm_end = self.get_forearm_end_position(self.looking_angle , left_upper_arm , "left")
            right_forearm_end = self.get_forearm_end_position(self.looking_angle , right_upper_arm , "right")

            left_forearm = Line(left_upper_arm.x2 , left_upper_arm.y2 , left_forearm_end[0] , left_forearm_end[1] , 2)
            right_forearm = Line(right_upper_arm.x2 , right_upper_arm.y2 , right_forearm_end[0] , right_forearm_end[1] , 2)

            angle_between_hands = self.get_angle_from_right_hand_to_left(right_forearm.x2 , right_forearm.y2 , left_forearm.x2 , left_forearm.y2)

            rifle = self.get_rifle(left_forearm , right_forearm , angle_between_hands)

        return left_upper_arm , right_upper_arm , left_forearm , right_forearm , rifle


    def get_drawing_parts(self):

        body = Circle(self.x , self.y , self.body_radius , self.body_radius)


        target = self.get_this_target()
        if target is None:
            self.behaviour = "idle"
            

        if self.is_this_unit_walking():
            left_upper_arm , right_upper_arm , left_forearm , right_forearm , rifle = self.calculate_arm_and_rifle_positions(target)

        elif self.is_this_unit_shooting():
            left_upper_arm , right_upper_arm , left_forearm , right_forearm , rifle = self.calculate_arm_and_rifle_positions(target)

        elif self.is_this_unit_idle():

            left_upper_arm , right_upper_arm , left_forearm , right_forearm , rifle = self.calculate_arm_and_rifle_positions(target)

        return [body, left_upper_arm , right_upper_arm , left_forearm , right_forearm , rifle]
