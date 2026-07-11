# Planetary Simulation & Asteroid Collision Prediction

A Python application that simulates the motion of planets around the Sun using Newtonian gravitational physics while generating dynamic asteroids and predicting their collision outcomes using a machine learning model. The project combines numerical simulation, object-oriented programming, data generation, and machine learning within an interactive Pygame visualisation.
<p align="center">
<img width="396" height="368" alt="image" src="https://github.com/user-attachments/assets/5ee34852-1222-4ce9-a1e6-90bcf1ab7937" />
</p>

---

## Features

The simulation models the Sun, Mercury, Venus, Earth and Mars using real astronomical values for mass, distance and orbital velocity. Users can zoom in and out of the simulation, hover over planetary orbits, view information panels containing planetary data and fun facts, and generate new asteroids at the press of a key.

### Controls

| Key | Action |
|------|--------|
| **Z** | Zoom In |
| **X** | Zoom Out |
| **N** | Generate a new asteroid and display its mass, velocity, radius, prediction confidence and most likely impact target |
| **R** | Remove all asteroids |
| **Hover over a planet's orbit** | Highlight the orbit |
| **Click a planet's orbit** | Display information about the selected planet |

<p align="center">
<img width="398" height="397" alt="image" src="https://github.com/user-attachments/assets/cf77c5c1-17bc-4f1e-8d43-bb680b22ad0c" />
</p>

---

## How the Simulation Works

Each celestial body is represented as an object with its own mass, position, and velocity. Every frame, the gravitational force between bodies is calculated using Newton's Law of Universal Gravitation:

F = G × (m₁m₂ / r²)

These forces determine each body's acceleration, allowing their velocities and positions to be continuously updated using a one-day timestep. Planetary masses, orbital distances and initial velocities are based on real astronomical data, producing stable and realistic orbital motion around the Sun.

When an asteroid is generated, it is placed at a random orbital distance and assigned an initial velocity approximately perpendicular to its radius vector to create a realistic orbit. Small random velocity variations are then applied to generate unique asteroid trajectories.

---

## Machine Learning

A Random Forest Classifier was trained using thousands of simulated asteroid trajectories. Features including the asteroid's initial position, velocity, orbital distance, mass and radius are used to predict whether it is likely to collide with a planet or continue orbiting safely.

If a collision is predicted, a second machine learning model estimates the most likely target planet. Both the prediction confidence and predicted impact target are displayed within the simulation through an interactive AI analysis panel.
<p align="center">
<img width="370" height="310" alt="image" src="https://github.com/user-attachments/assets/e6ee94cb-e8fb-4a02-9001-93aa30965329" />
</p>

---

## Technologies Used

- Python
- Pygame
- Scikit-learn
- Joblib

---

## Project Structure

```text
main.py                 #runs the main simulation loop, event handling and user interactions
planet.py               #defines the Planet class and implements gravitational physics calculations
asteroid.py             #defines the Asteroid class and its orbital motion behaviour
settings.py             #stores window settings, colours, fonts and shared constants
train_model.py          #trains the Random Forest model used to predict asteroid collisions
train_target_model.py   #trains the model used to predict the most likely impact target
```

---

## Running the Project

Clone the repository, install the required dependencies and run:

```bash
python main.py
```

---

## Future Improvements

Future improvements I would like to implement include:

- **Simulating the outer planets** (Jupiter, Saturn, Uranus and Neptune) to create a more complete and realistic Solar System simulation.

- **Training the machine learning models on a larger dataset** containing more simulated asteroid trajectories to improve prediction accuracy and generalisation.

- **Including additional orbital features** such as orbital eccentricity, inclination and acceleration when training the models to provide more informative predictions.

- **Adding collision animations and visual effects** so that asteroid impacts are displayed in a more engaging and realistic way within the simulation.

- **Allowing users to customise asteroid launch parameters**, such as the asteroid's starting position, velocity and mass, to explore how different conditions affect its trajectory and collision outcome.



