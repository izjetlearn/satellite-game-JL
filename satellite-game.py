import pgzrun
from random import randint
from time import time

WIDTH=800
HEIGHT=600

satellites=[]
lines=[]
next_satellite=0

start_time=0
total_time=0
end_time=0
time_limit=30

number_of_satellites=int(input("Enter the number of satellites you want (more satellites = harder level):"))

game_over=False


def create_satellites():
    global start_time
    for count in range(0,number_of_satellites):
        satellite = Actor("satellite")
        satellite.pos=randint(0,WIDTH), randint(0,HEIGHT)
        satellites.append(satellite)
    start_time=time()

def draw():
    global total_time
    screen.blit("background (1)",(0,0))

    number=1
    for satellite in satellites:
        screen.draw.text(str(number),(satellite.pos[0], satellite.pos[1]+20))
        satellite.draw()
        number=number+1

    for line in lines:
        screen.draw.line(line[0], line[1], (255,0,0))

    if not game_over:
        total_time=time()-start_time

        screen.draw.text(str(round(total_time)), (10,10), fontsize=30)

    if game_over == True:
        screen.draw.text("Game Over", (400,300), fontsize=100)

def update():
    global game_over
    if not game_over:
        if time()-start_time >= time_limit:
            game_over=True


def on_mouse_down(pos):
    global next_satellite,lines

    if next_satellite<number_of_satellites:
        if satellites[next_satellite].collidepoint(pos):
            if next_satellite:
                    lines.append((satellites[next_satellite-1].pos, satellites[next_satellite].pos))
            next_satellite=next_satellite+1
        else:
             lines=[]
             next_satellite=0
     
create_satellites()

pgzrun.go()
