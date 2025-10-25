import turtle #Turtle
import random #Random number
import math #Cos & sin
import time # Time sleep
from PIL import Image #Open and resize image
from astropy.time import Time
import astropy.units as u

# --- Constants ---
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700

# --- Resize Image ---
def resize_image(input_path, output_path, size):
        img = Image.open(input_path)
        resized_img = img.resize(size, Image.LANCZOS)
        resized_img.save(output_path, format="GIF")

resize_image("mercury-planet.gif", "mercury.gif", (35, 35))
resize_image("venus-planet.gif", "venus.gif", (40, 40))
resize_image("earth-planet.gif", "earth.gif", (45, 45))
resize_image("mars-planet.gif", "mars.gif", (35, 35))
resize_image("jupiter-planet.gif", "jupiter.gif", (110, 110))
resize_image("saturn-planet.gif", "saturn.gif", (140, 100))
resize_image("moon-planet.gif", "moon.gif", (20, 20))

# --- Planet Data ---
image_path = ["mercury.gif", "venus.gif", "earth.gif", "mars.gif", "jupiter.gif", "saturn.gif"]
planet_names = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn"]

# Time scale, Ex : 0.5 (2 frame = 1d or 2 steps = 1d)
time_scale = 0.5

# Orbit radius (px), label distance, angular speed (deg/step), starting angle

PLANETS = [
    (130, 15, 360 / 88 * time_scale, 0),
    (210, 18, 360 / 224 * time_scale, 0),
    (290, 18, 360 / 365 * time_scale, 0),
    (390, 16, 360 / 687 * time_scale, 0),
    (520, 57, 360 / 4333 * time_scale, 40),
    (680, 44, 360 / 10759 * time_scale, 0)
]

#==============================================================================================

# --- Setup Screen ---
screen = turtle.Screen()
screen.bgpic("sun-bg.gif")
screen.bgcolor("black")
screen.title("Solar System Simulation")
screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)

for img in image_path :
    screen.addshape(img) #All planets
screen.addshape("moon.gif")

# --- Draw Background Stars ---
screen.tracer(0)
def draw_stars():
    star_drawer = turtle.Turtle()
    star_drawer.hideturtle()
    star_drawer.speed(0)
    star_drawer.penup()
    star_drawer.color("white")
    for _ in range(400):
        x = random.randint(-SCREEN_WIDTH , SCREEN_WIDTH)
        y = random.randint(-SCREEN_HEIGHT , SCREEN_HEIGHT)
        size = random.choices([1, 2, 3])
        star_drawer.goto(x, y)
        star_drawer.dot(size)

draw_stars()

# --- Draw ecliptic rings ---
def draw_ecliptic(radius):
    ecliptic = turtle.Turtle()
    ecliptic.hideturtle()
    ecliptic.speed(0)
    ecliptic.color("white")
    ecliptic.pensize(1.2)
    ecliptic.penup()
    for angle in range(360):
        rad = math.radians(angle)
        x = radius * math.cos(rad)
        y = radius * math.sin(rad) /1.7
        ecliptic.goto(x, y)
        ecliptic.pendown()

for i in range (len(PLANETS)) :
    draw_ecliptic(PLANETS[i][0])

#==============================================================================================

# --- Planet Class ---
class Planet:
    def __init__(self, name, image_file, orbit_radius, label_distance, angular_speed, start_angle):
        self.name = name
        self.orbit_radius = orbit_radius
        self.label_distance = label_distance
        self.angular_speed = angular_speed
        self.angle = start_angle

        #Turtle for image
        self.t = turtle.Turtle()
        self.t.shape(image_file)
        self.t.penup()
        self.t.speed(0)

        #Turtle for label
        self.label_t = turtle.Turtle()
        self.label_t.hideturtle()
        self.label_t.penup()
        self.label_t.color("white")

    def update_position(self):
        # We + with self.angle cuz it need to turn for 1 frame ( or 1 step )
        self.angle = (self.angle + self.angular_speed) % 360 #Cuz 360 deg = 0 deg
        rad = math.radians(self.angle)
        x = self.orbit_radius * math.cos(rad) #Using circular motion formulas
        y = self.orbit_radius * math.sin(rad) /1.7
        self.t.goto(x, y)

        # Label planet name
        self.label_t.clear()
        self.label_t.goto(x, y + self.label_distance)
        self.label_t.write(self.name, align="center", font=("Arial", 8, "bold"))

class Moon:
    def __init__(self, image_file, orbit_radius, label_distance, angular_speed, start_angle, earth_planet):
        self.orbit_radius = orbit_radius
        self.label_distance = label_distance
        self.angular_speed = angular_speed
        self.angle = start_angle
        self.earth = earth_planet

        self.t = turtle.Turtle()
        self.t.shape(image_file)
        self.t.penup()
        self.t.speed(0)

        #Label turtle
        self.label_t = turtle.Turtle()
        self.label_t.hideturtle()
        self.label_t.penup()
        self.label_t.color("white")

    def update_position(self):
        self.angle = (self.angle + self.angular_speed) % 360
        rad = math.radians(self.angle)
        moon_x = self.orbit_radius * math.cos(rad)
        moon_y = self.orbit_radius * math.sin(rad)
        earth_x, earth_y = self.earth.t.pos()
        x = earth_x + moon_x
        y = earth_y + moon_y
        self.t.goto(x, y)

        #Label
        self.label_t.clear()
        self.label_t.goto(x, y + (self.label_distance + 10))
        self.label_t.write("Moon", align="center", font=("Arial", 8, "bold"))


#==============================================================================================


# --- Time Display Class ---
class SimulationTime:
    def __init__(self, start_date):
        self.time = Time(start_date)
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.penup()
        self.t.color("white")
        self.t.goto(-750, 400)

    def update(self, earth_angular_speed):
        days_per_degree = 365 / 360
        days_advanced = earth_angular_speed * days_per_degree
        self.time += days_advanced * u.day
        self.t.clear()
        self.t.write(f"Date: {self.time.strftime('%Y-%m-%d')}", font=("Arial", 14, "bold"))

# --- Create Planets ---
planets = []
for i in range(len(PLANETS)):
    data = PLANETS[i]
    name = planet_names[i]
    img = image_path[i]
    planets.append(Planet(name, img, *data))

# --- Create Moon ---
moon = Moon("moon.gif", orbit_radius=30, label_distance=2, angular_speed=360/30 * time_scale, start_angle=0, earth_planet=planets[2])

# --- Initialize Simulation Time ---
sim_time = SimulationTime("2025-01-01")

# --- Animation Loop ---
screen.tracer(0)

def animate():
    while True:
        for planet in planets:
            planet.update_position()
        moon.update_position()
        earth_speed = PLANETS[2][2]
        sim_time.update(earth_speed)
        screen.update()
        time.sleep(0.01)

animate()
