import pygame as pg
import numpy as np
import random as rand

MeterToPixel = 20
RangeSize = [20, 40] 
ScreenSize = [RangeSize[0]*MeterToPixel, RangeSize[1]*MeterToPixel]

carSize = np.array([2,3])
n = 10

# Arrays 
CarsPos = np.zeros((n,2))
CarsVel = np.zeros((n,2))
CarsAcc = np.zeros((n,2))
CarsMaxVel = np.zeros((n,2))
CarsMaxAcc = np.zeros((n,2))

for i in range(n):
    CarsPos[i] = [10,rand.randrange(carSize[1],RangeSize[1] - carSize[1])]
    CarsMaxVel[i] = rand.randrange(25, 35, 1)
    CarsMaxAcc[i] = rand.randrange(2, 4.5, 0.5)

def DrawAllCars

pg.init()
screen = pg.display.set_mode(ScreenSize)

running = True

 

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    

    screen.fill((0, 0, 0))
    pg.display.flip()

pg.quit()