from microbit import *
import radio

radio.config(group=42)
radio.on()

uart_buffer = ""
radio_buffer = ""

def decode_from_buffer(buffer):
    if "|" not in buffer:
        return None, buffer

    length_str, rest = buffer.split("|", 1)
    if not length_str.isdigit():
        return None, ""

    length = int(length_str)
    if len(rest) < length:
        return None, buffer

    msg = rest[:length]
    buffer = rest[length:]
    return msg, buffer

def encode(msg):
    return str(len(msg))+"|"+msg

while True:

    if button_a.was_pressed():
        radio.send("4|ping")
    if button_b.was_pressed():
        radio.send("\n")

    # 1. Check if PC sent something
    if uart.any():
        uart_buffer += uart.read().decode()

        while True:
            msg, uart_buffer = decode_from_buffer(uart_buffer)
            if msg is None:
                break

            # Forward decoded message to radio
            radio.send(encode(msg))

    # 2. Check if micro:bit B responded
    packet = radio.receive()
    if packet:
        radio_buffer  += packet

        while True:
            msg, radio_buffer = decode_from_buffer(radio_buffer)
            if msg is None:
                break
            display.scroll(msg, wait=False)

            uart.write(msg + "\n")

    sleep(10)
