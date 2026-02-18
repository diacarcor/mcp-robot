## 🤖 Micro:Bit Robot MCP Controller

This project connects an LLM-powered CLI assistant to a physical Micro:Bit robot using the Model Context Protocol (MCP). It allows you to control the robot (move forward, backward, rotate) through natural language commands.

![Robot](/robot.png)

The system consists of:

- An MCP Server that exposes robot control tools

- An MCP Client that connects to the server via stdio

- A CLI Chat Application powered by Anthropic Claude

- A Micro:Bit serial gateway interface that receives commands via serial and forwards them over **micro:bit Radio**.

- A Micro:bit [robot](https://www.keyestudio.com/products/keyestudio-micro-bit-4wd-mecanum-robot-car-v20-diy-smart-kit-with-microbit-board) which receives commands over Radio, executes it (mecanum car), then sends a response back over Radio.

---

### 🏗️ Architecture Overview

![Architecture Overview](/diagram.png)

#### Sequence Diagram
![Sequence Diagram](/sequence_diagram.png)

---
### 🚀 Features

The MCP server exposes the following tools:

| Tool Name             | Description                                                |
| --------------------- | ---------------------------------------------------------- |
| `move_robot_forward`  | Move the robot forward for a given number of milliseconds  |
| `move_robot_backward` | Move the robot backward for a given number of milliseconds |
| `rotate_robot_left`   | Rotate the robot left by a specified number of degrees     |
| `rotate_robot_right`  | Rotate the robot right by a specified number of degrees    |

These tools are defined using FastMCP and can be discovered dynamically by the MCP client.

---

### ⚙️ Requirements

- Python 3.10+

- Anthropic API Key

- Micro:Bit connected via serial

- Optional: uv (for running the server)
---

### 🔐 Environment Variables

Create a .env file:

```env
CLAUDE_MODEL=your-claude-model-name
ANTHROPIC_API_KEY=your-anthropic-api-key
USE_UV=0
```

- `CLAUDE_MODEL` → Claude model name (e.g. claude-sonnet-4-5)
- `ANTHROPIC_API_KEY` → Your Anthropic API key
- `USE_UV=1` → If using uv run to start the MCP server
---

### ▶️ Running the Application

Standard Python
```bash
python main.py
```

Using UV
```bash
uv run main.py
```
---

### 🧠 How It Works

1️⃣ MCP Server

The server is implemented in `micro_bit_robot_mcp_server.py` using `FastMCP`.

It defines robot control tools such as:

```python
@mcp.tool(name="move_robot_forward")
def move_robot_forward(time: int):
    return send_command(f"forward:{time}")
```

---

2️⃣ MCP Client

The client `mcp_client.py` connects to the MCP server using:

- `StdioServerParameters`
- `ClientSession`
- Async context management

It supports:

- Listing tools
- Calling tools
- Reading resources
- Listing prompts
---

3️⃣ CLI + Claude Integration
`main.py:`
- Loads environment variables
- Instantiates the Claude service
- Starts the MCP client
- Launches an interactive CLI chat session

The LLM:

- Understands user intent
- Selects appropriate MCP tools
- Executes robot commands
---

### 🛠️ Example Usage
```
> Move the robot forward for 2 seconds
```

Claude will:

1. Convert seconds → milliseconds
2. Call tool `move_robot_forward`
3. Execute serial command: `forward:2000`
4. Send command to the micro:bit robot via radio

---
### 🔌 Micro:Bit Integration
Robot communication is handled by bridging **PC serial commands** to a **micro:bit radio link**, so the **micro:bit robot car** can be controled wirelessly.

1. **PC Serial Client**  
   Sends a command string over USB serial to a “gateway” micro:bit.

2. **Gateway micro:bit (Serial Receiver / Radio Sender)**  
   Receives framed messages over UART, forwards them over **micro:bit Radio**.

3. **Robot micro:bit (Radio Receiver / Robot Command Executor)**  
   Receives the framed command over Radio, executes it (mecanum car), then sends a framed response back over Radio.

4. **Gateway micro:bit**  
   Forwards the response back to the PC over UART (as a newline-terminated line).

#### Message framing

Both UART(serial) and Radio use a simple length-prefix framing:

```
<length>|<payload>
```

Example:

```
4|ping
```

This framing is used end-to-end to safely reconstruct messages even if packets/chunks arrive split.

---

### 📚 Technologies Used
- Python AsyncIO
- Model Context Protocol (MCP)
- FastMCP
- Anthropic Claude API
- Pydantic
- dotenv
- BBC micro:bit
- Keyestudio Micro bit 4WD Mecanum Robot Car V2.0
---

### 🧭 Future Improvements
- Add obstacle detection
- Add predefined movement sequences
- Add robot state feedback as MCP resources
- Add web interface
- Add logging dashboard
---

### 📝 License
MIT License