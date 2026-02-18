import logging
import serial
import time
import argparse
import sys
from micro_bit_serial_connection import get_serial_connection

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)

logger = logging.getLogger(__name__)

def encode(msg):
    return f"{len(msg)}|{msg}"


def send_command(cmd, ser=None, timeout=5, retries=1):
    """
    Sends a command to the micro:bit and waits for a response.
    - timeout: max seconds to wait for a response
    - retries: number of retry attempts if timeout occurs
    """
    if not ser:
        ser = get_serial_connection()
    for attempt in range(retries + 1):
        try:
            # Send command
            logger.info("Command to send: %s", cmd)
            ser.flush()
            ser.reset_input_buffer()
            ser.reset_output_buffer()
            ser.write((encode(cmd)).encode())

            # Wait for response
            start = time.time()
            while time.time() - start < timeout:
                if ser.in_waiting:
                    reply = ser.readline().decode().strip()
                    logger.info("Reply: %s", reply)
                    ser.close()
                    return reply

                time.sleep(0.05)

            # Timeout
            if attempt < retries:
                print(f"[WARN] Timeout, retrying ({attempt+1}/{retries})...", file=sys.stderr)
            else:
                ser.close()
                return "ERROR: TIMEOUT"

        except serial.SerialException as e:
            return f"ERROR: SerialException: {e}"

    return "ERROR: UNKNOWN"


def main():
    parser = argparse.ArgumentParser(description="Send command to micro:bit via serial.")
    parser.add_argument("command", help="Command to send to the micro:bit")
    parser.add_argument("--port", default="COM8", help="Serial port (default COM6)")
    parser.add_argument("--baud", type=int, default=115200, help="Baud rate (default 115200)")
    parser.add_argument("--timeout", type=float, default=5, help="Response timeout in seconds")
    parser.add_argument("--retries", type=int, default=1, help="Retry attempts (default 1)")

    args = parser.parse_args()

    ser = get_serial_connection()

    reply = send_command(args.command, ser)

    ser.close()

    # Exit with error code if needed
    if reply.startswith("ERROR"):
        sys.exit(2)
    else:
        sys.exit(0)



if __name__ == "__main__":
    main()
