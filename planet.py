import pygame
import math
from settings import *
pygame.init()
class Planet:
    
    #distance from sun in metres (x1000)
    AU = 149.6e6 * 1000
    G = 6.67428e-11
    #1 AU = 100 pixels, SCALE brings things to scale relative to the 800x800 screen 
    SCALE = 250 / AU #make 250 smaller if u want everything to get closer to sun
    TIMESTEP = 3600*24 #updates the planet simulation 1 day at a time 
    #meters per pixel - for consistent conversions
    pixel_to_m = AU/250 
    
    def __init__(self, x, y, radius, colour, mass):
        self.x = x
        self.y = y
        self.radius = radius
        self.colour = colour
        self.mass = mass
        #tells us if its a sun because we dont want to draw the orbit of the sun, so we need to know if the current planet's orbit we are trying to draw is the sun
        self.sun = False
        self.distance_to_sun = 0
        self.orbit = []
        self.x_vel = 0
        self.y_vel = 0
        self.name = ""
        self.fun_fact = ""
        self.radius_m = self.radius* Planet.pixel_to_m

          

#draws planets when we call this method
    def draw(self, win, hovered_planet):
        #want to planets from centre of screen so we add width/2
        x = self.x * self.SCALE + WIDTH / 2
        y = self.y * self.SCALE + HEIGHT / 2

        if len(self.orbit) > 2:
            updated_points = []
            for point in self.orbit:
                x, y = point
                x = x * self.SCALE + WIDTH / 2
                y = y * self.SCALE + HEIGHT / 2 
                updated_points.append((x, y))
            if self == hovered_planet:
                if self.colour == RED:
                    orbit_colour = GLOW_RED
                elif self.colour == YELLOW:
                    orbit_colour = GLOW_YELLOW
                elif self.colour == BLUE:
                    orbit_colour = GLOW_BLUE
                elif self.colour == DARK_GREY:
                    orbit_colour = GLOW_GREY
                elif self.colour == WHITE:
                    orbit_colour = GLOW_WHITE
                pygame.draw.lines(win, orbit_colour, False, updated_points, 4)
            else:
                pygame.draw.lines(win, self.colour, False, updated_points, 2)
        if self == hovered_planet:
            if self.colour == RED:
                orbit_colour = GLOW_RED
            elif self.colour == YELLOW:
                orbit_colour = GLOW_YELLOW
            elif self.colour == BLUE:
                orbit_colour = GLOW_BLUE
            elif self.colour == DARK_GREY:
                orbit_colour = GLOW_GREY
            elif self.colour == WHITE:
                orbit_colour = GLOW_WHITE
            pygame.draw.circle(win,orbit_colour, (x, y), self.radius + 3)
        else:
            pygame.draw.circle(win,self.colour, (x, y), self.radius)
       
        #rounding this to 1 dp (hence the 1)
        if not self.sun:
            distance_text = FONT.render(f"{round(self.distance_to_sun/1000)}km", 1, WHITE)
            win.blit(distance_text, (x - distance_text.get_width()/2, y - distance_text.get_height()/2))

    def attraction(self,other):
        other_x, other_y = other.x, other.y
        distance_x = other_x - self.x
        distance_y = other_y - self.y   
        distance = math.sqrt(distance_x ** 2 + distance_y ** 2)
        
        if other.sun:
            self.distance_to_sun = distance
        
        force = self.G * self.mass * other.mass / distance**2
        theta = math.atan2(distance_y, distance_x)
        force_x = math.cos(theta) * force
        force_y = math.sin(theta) * force
        return force_x, force_y
    
    def update_position(self, planets):
        total_fx = total_fy = 0
        for planet in planets:
            if self == planet:
                continue
            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        self.x_vel += total_fx/self.mass * self.TIMESTEP
        self.y_vel += total_fy/self.mass * self.TIMESTEP

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP
        self.orbit.append((self.x, self.y))