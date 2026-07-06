from settings import *
from planet import Planet
from asteroid import Asteroid
import pygame
import math
import random
import csv
import os
import joblib
pygame.init()
 
model = joblib.load("asteroid_model.pkl")
planet_model = joblib.load("planet_model.pkl")

pygame.display.set_caption("Planet Simulation")

def draw_text(surface, text, colour, rect, font):
    words = text.split(" ")

    line = ""
    y = rect.y

    for word in words:
        test_line = line + word + " "

        if font.size(test_line)[0] < rect.width:
            line = test_line
        else:
            rendered = font.render(line, True, colour)
            surface.blit(rendered, (rect.x, y))
            y += font.get_height() + 3
            line = word + " "

    if line:
        rendered = font.render(line, True, colour)
        surface.blit(rendered, (rect.x, y))


#need a constant loop running the entire time the simulation is running (whenever you are making a game - to keep track of different events that are running)
def main():
    run = True
    #ensures simulation runs at same, synchronised speed regardless of processor/computer
    clock = pygame.time.Clock()
    sun = Planet(0, 0, 30, YELLOW, 1.98892*10**30)
    sun.sun = True #defined a self.sun earlier on and are using it again (by changing it to true) so we dont draw sun orbit

    earth = Planet(-1*Planet.AU, 0, 16, BLUE, 5.9742 * 10**24) #-1 means we are going to the left
    earth.y_vel = 29.783 * 1000

    mars = Planet(-1.524 * Planet.AU, 0, 12, RED, 6.30 * 10**23)
    mars.y_vel = 24.077 * 1000

    mercury = Planet(0.387 * Planet.AU, 0, 8, DARK_GREY, 0.330 * 10**23)
    mercury.y_vel = -47.4 * 1000

    venus = Planet(0.723*Planet.AU, 0, 14, WHITE, 4.8685 * 10**24)
    venus.y_vel = -35.02 * 1000
    
    planets = [sun, earth, mars, mercury,venus]
    asteroids = []
    selected_planet = None
    hovered_planet = None
    selected_asteroid = None
    sun.name = "Sun"
    mercury.name = "Mercury"
    venus.name = "Venus"
    earth.name = "Earth"
    mars.name = "Mars"
    earth.fun_fact = "Earth is the only known planet to support intelligent life. It is also slowly drifting away from the Moon, which moves about 3.8 cm farther away each year. Hundreds of millions of years ago, this meant a day on Earth lasted only around 18 hours."
    mars.fun_fact = "Mars is home to Olympus Mons, the tallest volcano in the Solar System, standing nearly three times higher than Mount Everest. It also experiences enormous dust storms that can engulf the entire planet and last for months."
    venus.fun_fact = "Venus is the hottest planet in the Solar System. It rotates backwards, and so slowly that one day lasts longer than one year. Its atmosphere is so dense that the surface pressure is equivalent to being about 900 metres underwater on Earth, causing most spacecraft to survive for only about an hour."
    mercury.fun_fact = "Mercury rotates so slowly that one day lasts longer than one year. It also has an unusually large iron core, and as the core cools, the planet slowly shrinks by a few centimetres each year."
    sun.fun_fact = "The Sun contains 99.8% of the Solar System's mass. Although sunlight reaches Earth in just over 8 minutes, the energy produced in the Sun's core takes hundreds of thousands of years to reach the surface before escaping into space."

    def generate_asteroid():
        #so we are generating stable belt asteroids and near-Earth asteroids
        if random.random() < 0.7:
            distance = random.uniform(2.2, 3.5) * Planet.AU
        else:
            distance = random.uniform(0.8, 1.8) * Planet.AU
        angle = random.uniform(0, 2 * math.pi)
        x = distance * math.cos(angle)
        y = distance * math.sin(angle)
        start_distance = math.sqrt(x**2 + y**2)
        radius = random.randint(2, 6)
        mass = (radius ** 3) * 5e9 #so mass is related to volume to make it more accurate
        asteroid = Asteroid(
            x,
            y,
            radius,
            WHITE,
            mass
        )
        #to calculate orbital velocity, we use the formula for speed of a circular orbit
        speed = math.sqrt(
            Planet.G * sun.mass / distance
        )
        #velocity should be perpendicular to radius
        asteroid.x_vel = -speed * math.sin(angle)
        asteroid.y_vel = speed * math.cos(angle)
        asteroid.x_vel += random.uniform(-5000, 5000)
        asteroid.y_vel += random.uniform(-5000, 5000)
        asteroid.start_vx = asteroid.x_vel
        asteroid.start_vy = asteroid.y_vel
        starting_speed = math.sqrt(
            asteroid.x_vel**2 +
            asteroid.y_vel**2
        ) / 1000
        starting_distance = asteroid.start_distance / Planet.AU
        features = [[
            asteroid.start_x,
            asteroid.start_y,
            start_distance,
            asteroid.start_vx,
            asteroid.start_vy,
            asteroid.mass,
            asteroid.radius
        ]]
        prediction = model.predict(features)[0]
        confidence = model.predict_proba(features)[0].max()
        if prediction == "Collision":
            planet = planet_model.predict(features)[0]
        else:
            planet = "None"
        asteroid.prediction = prediction
        asteroid.confidence = confidence
        asteroid.target_planet = planet
        asteroid.starting_speed = starting_speed
        asteroid.starting_distance = starting_distance
        
        return asteroid
    
    def draw_ai_panel(asteroid):
        box_width = 350
        box_height = 290

        box_x = WIDTH//2 - box_width//2
        box_y = HEIGHT//2 - box_height//2
        pygame.draw.rect(
            WIN,
            (30,30,30),
            (box_x, box_y, box_width, box_height)
        )

        pygame.draw.rect(
            WIN,
            WHITE,
            (box_x, box_y, box_width, box_height),
            2
        )
        title = FONT.render(
            "AI ASTEROID ANALYSIS",
            True,
            WHITE
        )

        WIN.blit(title, (box_x+20, box_y+20))
        prediction_text = FONT.render(
            f"Predicted Outcome: {selected_asteroid.prediction}",
            True,
            WHITE
        )

        WIN.blit(prediction_text, (box_x+20, box_y+60))
        confidence_text = FONT.render(
            f"Confidence: {selected_asteroid.confidence:.0%}",
            True,
            WHITE
        )

        WIN.blit(confidence_text, (box_x+20, box_y+90))
        planet_text = FONT.render(
            f"Most Likely Target: {selected_asteroid.target_planet}",
            True,
            WHITE
        )

        WIN.blit(planet_text, (box_x+20, box_y+120))
        distance_text = FONT.render(
            f"Distance: {selected_asteroid.starting_distance:.2f} AU",
            True,
            WHITE
        )

        WIN.blit(distance_text, (box_x+20, box_y+180))
        mass_text = FONT.render(
            f"Mass: {selected_asteroid.mass:.2e} kg",
            True,
            WHITE
        )

        WIN.blit(mass_text, (box_x+20, box_y+210))
        radius_text = FONT.render(
            f"Radius: {selected_asteroid.radius}",
            True,
            WHITE
        )

        WIN.blit(radius_text, (box_x+20, box_y+240))

    def draw_planet_panel(planet):
        #drawing the box
        pygame.draw.rect(WIN,
                            (30, 30, 30),
                            #x,y,width,height
                            (30,30,320,360)
                        )
        #drawing the box border
        pygame.draw.rect(WIN,
                            WHITE,
                            (20,20,340,380),
                            2 #thickness is 2 pixels
                        )
        #add the name of the planet that we are going to provide info on:
        x = 40
        y = 40
        line_gap = 28

        #title (underlined & bigger)
        title_font = pygame.font.SysFont("consolas", 22, bold=True)
        title_font.set_underline(True)

        name_text = title_font.render(selected_planet.name, True, WHITE)
        WIN.blit(name_text, (x, y))
        y += line_gap + 10

        #mass
        label = BOLD_FONT.render("Mass:", True, WHITE)
        value = FONT.render(f"{selected_planet.mass:.2e} kg", True, WHITE)

        WIN.blit(label, (x, y))
        WIN.blit(value, (x + 90, y))
        y += line_gap

        #speed
        speed = math.sqrt(
            selected_planet.x_vel**2 +
            selected_planet.y_vel**2
        )

        label = BOLD_FONT.render("Speed:", True, WHITE)
        value = FONT.render(f"{speed/1000:.1f} km/s", True, WHITE)

        WIN.blit(label, (x, y))
        WIN.blit(value, (x + 90, y))
        y += line_gap

        #fun fact
        fact_rect = pygame.Rect(x, y, 280, 200)

        draw_text(
            WIN,
            selected_planet.fun_fact,
            WHITE,
            fact_rect,
            FONT
        )

    def update_asteroids(asteroids, planets):
        remaining_asteroids = []
        for asteroid in asteroids:
            asteroid.update_position(planets)
            collided = False
            for planet in planets:
                distance = math.sqrt(
                    (asteroid.x - planet.x) ** 2 +
                    (asteroid.y - planet.y) ** 2
                )
                collision_distance = (
                    asteroid.radius_m +
                    planet.radius_m
                )
                if distance < collision_distance:
                    collided = True
                    break

            if not collided:
                asteroid.draw(WIN)
                remaining_asteroids.append(asteroid)
        return remaining_asteroids
    while run:
        #ensures it runs this loop (frame rate) max 60 times per sec
        clock.tick(60)
        #gets all different events occurring in pygame (e.g., key presses)
        WIN.fill((0, 0, 0))
        mouse_x,mouse_y = pygame.mouse.get_pos()
        hovered_planet = None
        planet_found = False
        for planet in planets:
            if planet_found:
                break
            for point in planet.orbit:
                x, y = point
                screen_x = x * Planet.SCALE + WIDTH / 2
                screen_y = y * Planet.SCALE + HEIGHT / 2
                distance = math.sqrt(
                    (mouse_x - screen_x) ** 2 +
                    (mouse_y - screen_y) ** 2
                )
                if distance < 20:
                    hovered_planet = planet
                    print(hovered_planet.name)  
                    planet_found = True
                    break
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            #when the user presses a key:
            if event.type == pygame.KEYDOWN:
                #if z is pressed, it means zoom in:
                if event.key == pygame.K_z:
                    Planet.SCALE *= 1.1; #10% bigger with each press
                #if x is pressed, it means zoom out:
                if event.key == pygame.K_x:
                    Planet.SCALE *= 0.9 #10% smaller with each press
                #if r is pressed, it means remove all asteroids
                if event.key == pygame.K_r:
                    asteroids.clear()
                #if n in pressed, it means generate a new asteroid
                if event.key == pygame.K_n:
                   asteroid = generate_asteroid()
                   asteroids.append(asteroid)
                   selected_asteroid = asteroid

            if event.type == pygame.MOUSEBUTTONDOWN:
                #to check whether the point that the mouse clicks is close to the orbit
                mouse_x,mouse_y = pygame.mouse.get_pos()
                planet_found = False
                for planet in planets:
                    if planet_found:
                        break
                    for point in planet.orbit:
                        x, y = point
                        screen_x = x * Planet.SCALE + WIDTH / 2
                        screen_y = y * Planet.SCALE + HEIGHT / 2
                        distance = math.sqrt(
                            (mouse_x - screen_x) ** 2 +
                            (mouse_y - screen_y) ** 2
                        )
                        if distance < 20:
                            selected_planet = planet
                            print(selected_planet.name)  
                            planet_found = True
                            break
                    if not planet_found:
                        selected_planet = None
                selected_asteroid = None
        for planet in planets:
            planet.update_position(planets)
            planet.draw(WIN, hovered_planet) 
        asteroids = update_asteroids(
                    asteroids,
                    planets
                )
        if selected_planet:
            draw_planet_panel(selected_planet)
        if selected_asteroid:
            draw_ai_panel(selected_asteroid)
        pygame.display.update()
    pygame.quit()

#calling this function
main()



    
    
    

    
