# ROS 2 Publisher & Subscriber and TurtleSim Square Movement

## Project Overview
This project demonstrates basic ROS 2 communication using Publisher and Subscriber nodes, along with controlling a simulated turtle to draw a square.

## 1. Publisher
- Sends a message every second.
- Message: `Robot is moving`
- Topic: `robot_status`

## 2. Subscriber
- Receives messages from the Publisher.
- Displays the received message in the terminal.

## 3. TurtleSim Square Movement
- Controls the turtle using velocity commands.
- Uses the `/turtle1/cmd_vel` topic.
- Moves the turtle to draw a square.

## Requirements
- Ubuntu
- ROS 2 Lyrical
- Python 3
- TurtleSim

## How to Run

### Source ROS 2
```bash
source /opt/ros/lyrical/setup.bash
```

### Run Publisher
```bash
python3 publisher.py
```

### Run Subscriber
```bash
python3 subscriber.py
```

### Run TurtleSim
```bash
ros2 run turtlesim turtlesim_node
```

### Run Turtle Movement
```bash
python3 turtle_circle.py
```

## Project Files
- `publisher.py`
- `subscriber.py`
- `turtle_circle.py`

## Conclusion
Successfully implemented ROS 2 Publisher and Subscriber communication and controlled a simulated turtle to draw a square.
