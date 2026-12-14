# TODO:
# 1. Simulation Score goes slightly above 100 at apogee
# 2. Falling Velocity can exceed terminal velocity

import random
import time
import math

clock = 0.0
targetAltitude = 5.0  # km

thrust = 0.0
fuel = 100.0
altitude = 0.0
verticalVelocity = 0.0
burnRate = 2.0
tiltAngle = 0.0
drift = 0.0
spinRate = 0.0
mass = 100.0
gravity = 9.8

dragFactor = 0.015 # lower for an object that is smoother, or higher for a more draggy object
terminalVelocity = -math.hypot(math.sqrt(abs(mass) * abs(gravity) / dragFactor), max(0.0, -verticalVelocity)) 

while True:
    fuel = fuel - (burnRate * 0.1)
    if fuel < 0:
        fuel = 0

    thrust = 2500 * (fuel / (fuel + 10))
    verticalVelocity = verticalVelocity + ((thrust / mass) - gravity) * 0.1

    altitude = altitude + (verticalVelocity * 0.1) / 1000

    tiltAngle = tiltAngle + random.uniform(-0.3, 0.3)
    drift = drift + random.uniform(-2.0, 2.0)
    spinRate = spinRate + random.uniform(-0.5, 0.5)

    tiltScore = 25 / (1 + (tiltAngle * tiltAngle) / 100)
    driftScore = 15 / (1 + (drift * drift) / 10000)
    spinScore = 15 / (1 + (spinRate * spinRate) / 400)
    altScore = 25 * (altitude / (altitude + (targetAltitude + 0.1) * 0.25))
    velScore = 15 * (verticalVelocity / (verticalVelocity + 30))
    fuelScore = 5 * (fuel / (fuel + 20))

    if thrust == 0 and altitude > 0: # for falling calculations
        if verticalVelocity < terminalVelocity:
            verticalVelocity == terminalVelocity
        else:
            verticalVelocity = verticalVelocity - (gravity/10) # decelleration - divide by 10 cos its 0.1s not 1s
    if clock > 0 and altitude <= 0:
        print("END OF FLIGHT SIMULATION")
        time.sleep(0.5)
        print("")
        print("Flight Report:")
        time.sleep(0.1)
        print(f"Ground Collision at {clock:.1f}s")
        time.sleep(0.1)
        print("Add more here")
        break


    statusScore = tiltScore + driftScore + spinScore + altScore + velScore + fuelScore

    caseNum = 0
    match statusScore:
        case s if 0 <= s < 8:
            caseNum = 1
        case s if 8 <= s < 16:
            caseNum = 2
        case s if 16 <= s < 24:
            caseNum = 3
        case s if 24 <= s < 32:
            caseNum = 4
        case s if 32 <= s < 40:
            caseNum = 5
        case s if 40 <= s < 48:
            caseNum = 6
        case s if 48 <= s < 56:
            caseNum = 7
        case s if 56 <= s < 64:
            caseNum = 8
        case s if 64 <= s < 72:
            caseNum = 9
        case s if 72 <= s < 80:
            caseNum = 10
        case s if 80 <= s < 88:
            caseNum = 11
        case s if 88 <= s < 96:
            caseNum = 12
        case s if 96 <= s <= 100:
            caseNum = 13
        case s if s > 100:
            caseNum = 14

    if altitude >= targetAltitude:
        print("Target Altitude Reached!")

    print(f"Time: {clock:.1f}s  Vertical Velocity: {verticalVelocity:.1f}m/s  Altitude: {altitude*1000:.1f}m  Score: {statusScore:.2f}")
    clock += 0.1
    time.sleep(0.1)
