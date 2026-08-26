import pygame as pg
import numpy as np
import random as rand

MeterToPixel = 20
RangeSize = [20, 40] 
ScreenSize = [RangeSize[0]*MeterToPixel, RangeSize[1]*MeterToPixel]

carSize = np.array([2,3])
n = 2

# Arrays 
CarsPos = np.zeros((n,2))
CarsVel = np.zeros((n,2))
CarsAcc = np.zeros((n,2))
CarsMaxVel = np.zeros((n,2))
CarsMaxAcc = np.zeros((n,2))

for i in range(n):
    CarsAcc[i,1] = 2
    CarsPos[i,0] = 9
    CarsPos[i,1] = rand.randrange(carSize[1],RangeSize[1] - carSize[1])
    #Set position, random y and constant x
    CarsMaxVel[i,1] = rand.randrange(25, 35)
    CarsMaxAcc[i,1] = rand.randrange(2, 5)
    #Set random max acceleration and velocity

def UpdateAllCars(dt):
    for i in range(n):
        #Make sure use followeing rules
        CarsVel[i,1] += CarsAcc[i,1] * dt
        if CarsVel[i,1] > CarsMaxVel[i,1]:
            CarsVel[i,1] = CarsMaxVel[i,1]


        if RangeSize[1] > (CarsPos[i,1] + CarsVel[i,1] * dt) + carSize[1]:
            CarsPos[i,1] += CarsVel[i,1] * dt 
        else :
            CarsPos[i,1] = 0
        #Have to subtract as the python screen up is less
        



def DrawAllCars():
    for i in range(n):
        RectCar = (MeterToPixel*CarsPos[i,0], MeterToPixel*CarsPos[i,1], MeterToPixel*carSize[0], MeterToPixel*carSize[1])
        pg.draw.rect(screen, (255,255,255) , RectCar)
        pg.draw.rect(screen, (255,0,0) , RectCar,2)

pg.init()
screen = pg.display.set_mode(ScreenSize)
clock = pg.time.Clock()
running = True

 

while running:
    dt = clock.tick(60) / 1000
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill((0, 0, 0))
    UpdateAllCars(dt)
    DrawAllCars()
    pg.display.flip()

pg.quit()