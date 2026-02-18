import serial
import time
import argparse
import sys

serial_connection: serial.Serial | None = None

def get_serial_connection(port:str="COM8", baud:int=115200, timeout:float=1) -> serial.Serial:
    global serial_connection

    try:
        serial_connection = serial.Serial(port=port, baudrate=baud, timeout=timeout)
        print(f"serial connection established: {serial_connection}")
        return serial_connection
    except Exception as e:
        print(f"ERROR: Could not open serial port: {e}", file=sys.stderr)
        #sys.exit(1)