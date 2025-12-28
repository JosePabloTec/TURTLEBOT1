from controller import Robot

robot = Robot()

print("All goodie in the hoodie")

timestep = int(robot.getBasicTimeStep())

RW_Motor = robot.getDevice("right wheel motor")
LW_Motor = robot.getDevice("left wheel motor")

RW_Motor.setPosition(float('inf'))
LW_Motor.setPosition(float('inf'))

RW_Motor.setVelocity(0.0)
LW_Motor.setVelocity(0.0)


lidar = robot.getDevice("LDS-01")
lidar.enable(timestep)

# Control

K_p = 0.8

while robot.step(timestep) != -1:
    ranges = lidar.getRangeImage()
    min_distance = min(ranges)
    print(f"Distance to object: {min_distance:.3f} m") 
    error = min_distance - 0.15
    tol = 0.01


    if error < tol:
        vel = 0.0
    else:
        vel = K_p*error
        RW_Motor.setVelocity(vel)
        LW_Motor.setVelocity(vel)
        
    print(f"Angular velocity ω (rad/s): {vel:.3f}") 
