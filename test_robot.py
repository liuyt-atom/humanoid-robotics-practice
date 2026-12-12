"""作业 1.1 第三项，按 Python 编程基础视频 45:25–46:08 的现场演示整理。"""

import time
import random

# 初始化机器人状态。
robot_name = "robot_1"
battery = 100.0
pos = 0.0
running = True
print(robot_name)


def move(current_pos, speed):
    noise = random.uniform(-0.1, 0.1)
    dist = speed + noise
    actual_pos = current_pos + dist
    return actual_pos


print(f"[{robot_name}] System booting")

while running:
    if battery < 20:
        print("low battery! system shutdown")
        running = False
        break

    pos = move(pos, 1.5)  # 每轮的基准位移为 1.5 m。
    battery = battery - 5.0
    print(f"Status: Moving | Pos: {pos:.2f}m | Battery: {battery}%")
    time.sleep(1.0)

print("system shutdown")
