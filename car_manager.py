from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager():
    def __init__(self):
        self.CARS = []
        self.move_distance = STARTING_MOVE_DISTANCE
    def create_car(self):
        chance_num = random.randint(1,6)
        if chance_num ==1:
            my_car=Turtle()
            my_car.shape("square")
            my_car.penup()
            my_car.shapesize(stretch_wid=1, stretch_len=2)
            my_car.color(random.choice(COLORS))
            self.CARS.append(my_car)

            y = random.randint(-250, 250)
            my_car.goto(300, y)


    def move(self):
        for cars in self.CARS:
            cars.backward(self.move_distance)

    def increase_speed(self):
        self.move_distance += MOVE_INCREMENT

