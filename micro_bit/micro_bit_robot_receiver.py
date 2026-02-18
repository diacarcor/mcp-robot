# Escribe tu código aquí :-)
from microbit import *
from keyes_mecanum_Car_V2 import *
import radio
import music

mecanumCar = Mecanum_Car_Driver_V2()
radio.config(group=42)
radio.on()

buffer = ""

def handle_message(msg):
    cmd, params = parse_command(msg)
    return execute(cmd, params)

def parse_command(cmd):
    """
    Splits command into parts.
    Example:
        'show:Hello'  -> ('show', ['Hello'])
        'rgb:10:20:30' -> ('rgb', ['10', '20', '30'])
        'ping' -> ('ping', [])
    """
    parts = cmd.split(":")
    name = parts[0]
    params = parts[1:] if len(parts) > 1 else []
    return name, params

def get_sleep_time_from_degrees(degrees):
    # 3000 ms is 360 degrees
    return (int(degrees) * 2100) / 360

def rotate_left(desired_degrees):
    mecanumCar.Motor_Upper_L(0, 60)
    mecanumCar.Motor_Lower_L(0, 60)
    mecanumCar.Motor_Upper_R(1, 60)
    mecanumCar.Motor_Lower_R(1, 60)
    return stopCar(get_sleep_time_from_degrees(desired_degrees))

def rotate_right(desired_degrees):
    mecanumCar.Motor_Upper_L(1, 60)
    mecanumCar.Motor_Lower_L(1, 60)
    mecanumCar.Motor_Upper_R(0, 60)
    mecanumCar.Motor_Lower_R(0, 60)
    return stopCar(get_sleep_time_from_degrees(desired_degrees))

def go_forward(speed, time):
    mecanumCar.Motor_Upper_L(1, speed)
    mecanumCar.Motor_Lower_L(1, speed)
    mecanumCar.Motor_Upper_R(1, speed)
    mecanumCar.Motor_Lower_R(1, speed)
    return stopCar(int(time))

def go_backward(speed, time):
    mecanumCar.Motor_Upper_L(0, speed)
    mecanumCar.Motor_Lower_L(0, speed)
    mecanumCar.Motor_Upper_R(0, speed)
    mecanumCar.Motor_Lower_R(0, speed)
    return stopCar(int(time))

def stopCar(time):
    sleep(time)
    mecanumCar.Motor_Upper_L(0, 0)
    mecanumCar.Motor_Lower_L(0, 0)
    mecanumCar.Motor_Upper_R(0, 0)
    mecanumCar.Motor_Lower_R(0, 0)
    return "ok"

def execute(cmd, params):
    # Add your custom commands here

    if cmd == "ping":
        music.play(music.BA_DING, wait=False)
        return "pong"
    elif cmd == "forward":
        if params:
            return go_forward(80, params[0])
        return "ERR: Missing parameter"
    elif cmd == "backward":
        if params:
            return go_backward(80, params[0])
        return "ERR: Missing parameter"
    elif cmd == "left":
        if params:
            return rotate_left(params[0])
        return "ERR: Missing parameter"
    elif cmd == "right":
        if params:
            return rotate_right(params[0])
        return "ERR: Missing parameter"
    else:
        msg = "ERR-UC: " + cmd
        display.scroll(msg, wait=False)
        return msg

while True:
    packet = radio.receive()
    if packet:
        buffer += packet

        while True:
            # Look for separator
            if "|" not in buffer:
                break

            length_str, rest = buffer.split("|", 1)

            if not length_str.isdigit():
                # Corrupt data → reset buffer
                buffer = ""
                break

            length = int(length_str)

            # Wait until full payload arrives
            if len(rest) < length:
                break

            payload = rest[:length]
            buffer = rest[length:]

            response = handle_message(payload)
            radio.send(str(len(response))+"|"+response)
    sleep(10)
