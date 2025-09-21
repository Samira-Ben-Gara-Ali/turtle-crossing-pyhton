import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
STARTING_MOVE_DISTANCE = 5
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()
score = Scoreboard()
screen.listen()
screen.onkey(player.go_forward,"Up" )
car_manager = CarManager()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move()


    for cars in car_manager.CARS:
        if player.distance(cars)<20:
            game_is_on = False
            score.over()
    if player.ycor() > player.finish_line_y:
        player.reset_position()
        score.level_up()
        car_manager.increase_speed()

screen.exitonclick()