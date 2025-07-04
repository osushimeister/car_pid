let enhance = 0
let d = 0
let i = 0
let p = 0
let integral = 0
let sensorDifference = 0
let previous_error = 0
let error = 0
let leftSensor = 0
let rightSensor = 0
let Kp = 50.0
let Ki = 0
let Kd = 25.0
basic.forever(function on_forever() {
    
    rightSensor = Kitronik_Move_Motor.readSensor(Kitronik_Move_Motor.LfSensor.Right)
    leftSensor = Kitronik_Move_Motor.readSensor(Kitronik_Move_Motor.LfSensor.Left)
    sensorDifference = leftSensor - rightSensor
    error = sensorDifference / 1023.0
    p = Kp * error
    i = Ki * (error + previous_error)
    d = Kd * (error - previous_error)
    enhance = p + i + d
    let previousDifference = sensorDifference
    Kitronik_Move_Motor.motorOn(Kitronik_Move_Motor.Motors.MotorRight, Kitronik_Move_Motor.MotorDirection.Forward, 20 + enhance)
    Kitronik_Move_Motor.motorOn(Kitronik_Move_Motor.Motors.MotorLeft, Kitronik_Move_Motor.MotorDirection.Forward, 20 - enhance)
})
