enhance = 0
d = 0
i = 0
p = 0
integral = 0
sensorDifference = 0
previous_error = 0
error = 0
leftSensor = 0
rightSensor = 0
Kp = 50.0
Ki = 0
Kd = 25.0

def on_forever():
    global rightSensor, leftSensor, previous_error, sensorDifference, p, i, d, enhance, integral, error
    rightSensor = Kitronik_Move_Motor.read_sensor(Kitronik_Move_Motor.LfSensor.RIGHT)
    leftSensor = Kitronik_Move_Motor.read_sensor(Kitronik_Move_Motor.LfSensor.LEFT)
    sensorDifference = leftSensor - rightSensor
    error = sensorDifference/1023.0
    p = Kp * error
    i = Ki * (error + previous_error)
    d = Kd * (error - previous_error)
    enhance = p + i + d
    previousDifference = sensorDifference

    Kitronik_Move_Motor.motor_on(Kitronik_Move_Motor.Motors.MOTOR_RIGHT,
        Kitronik_Move_Motor.MotorDirection.FORWARD,
        20+enhance)
    Kitronik_Move_Motor.motor_on(Kitronik_Move_Motor.Motors.MOTOR_LEFT,
        Kitronik_Move_Motor.MotorDirection.FORWARD,
        20-enhance)
basic.forever(on_forever)
