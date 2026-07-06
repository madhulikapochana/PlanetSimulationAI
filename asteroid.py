from planet import Planet
from settings import *
import pygame
import math
pygame.init()

class Asteroid(Planet):
    def __init__(self, x, y, radius, colour, mass):
        super().__init__(x, y, radius, colour, mass)
        self.x = x
        self.y = y
        self.start_x = x
        self.start_y = y
        self.radius = radius
        self.colour = colour
        self.mass = mass

        self.x_vel = 0
        self.y_vel = 0
        self.start_vx = 0
        self.start_vy = 0
        self.orbit = []
        self.radius_m = self.radius * Planet.pixel_to_m
        self.start_distance = math.sqrt(x**2 + y**2)
        self.steps = 0

    def draw(self, win):
        screen_x = self.x * Planet.SCALE + WIDTH / 2
        screen_y = self.y * Planet.SCALE + HEIGHT / 2

        pygame.draw.circle(
            win,
            self.colour,
            (screen_x, screen_y),
            self.radius
        )

        if len(self.orbit) > 2:
            updated_points = []

            for point in self.orbit:
                x, y = point
                x = x * Planet.SCALE + WIDTH / 2
                y = y * Planet.SCALE + HEIGHT/2
                
                updated_points.append((x, y))

            pygame.draw.lines(win, WHITE, False, updated_points, 1)

    def update_position(self, planets):
        total_fx = total_fy = 0

        for planet in planets:
            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        #applies acceleration from gravity
        self.x_vel += total_fx / self.mass * Planet.TIMESTEP
        self.y_vel += total_fy / self.mass * Planet.TIMESTEP

        #updates position
        self.x += self.x_vel * Planet.TIMESTEP
        self.y += self.y_vel * Planet.TIMESTEP

        self.orbit.append((self.x, self.y))