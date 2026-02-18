import logging
import sys
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from micro_bit_serial_client import send_command

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)

logger = logging.getLogger(__name__)

mcp = FastMCP("MicroBitRobotMCP", log_level="INFO")

@mcp.tool(
    name="move_robot_forward",
    description="Move the robot forward during the milliseconds given by the parameter and returns ok response if successful"
)
def move_robot_forward(
    time: int = Field(description="Time in milliseconds during which the robot should be moved forward")
):
  return send_command(f"forward:{time}")

@mcp.tool(
    name="move_robot_backward",
    description="Move the robot backward during the milliseconds given by the parameter and returns ok response if successful"
)
def move_robot_backward(
    time: int = Field(description="Time in milliseconds during which the robot should be moved backward")
):
  return send_command(f"backward:{time}")

@mcp.tool(
    name="rotate_robot_left",
    description="Rotate the robot to the left the degrees that are given by the parameter and returns ok response if successful"
)
def rotate_robot_left(
    degrees: int = Field(description="Amount of degrees which the robot should be rotated to the left")
):
  logger.info("Command to send: left:%d", degrees)
  return send_command(f"left:{degrees}")

@mcp.tool(
    name="rotate_robot_right",
    description="Rotate the robot to the right the degrees that are given by the parameter and returns ok response if successful"
)
def rotate_robot_right(
    degrees: int = Field(description="Amount of degrees which the robot should be rotated to the right")
):
  return send_command(f"right:{degrees}")


if __name__ == "__main__":
    mcp.run(transport="stdio")
