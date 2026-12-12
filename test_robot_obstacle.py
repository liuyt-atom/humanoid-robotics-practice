"""作业 1.2 第二项，模拟障碍物停机并绘制机器人位置。"""

import random
import time
from pathlib import Path

import matplotlib.pyplot as plt


def move(current_pos, speed):
    noise = random.uniform(-0.1, 0.1)
    return current_pos + speed + noise


def main(obstacle_pos=6.0):
    robot_name = "robot_1"
    battery = 100.0
    pos = 0.0
    positions = [pos]
    print(f"[{robot_name}] System booting | Obstacle: {obstacle_pos:.2f} m")

    while True:
        if battery < 20:
            print("low battery! system shutdown")
            break

        # 先计算预计位置。判断通过后再更新位置和电量。
        next_pos = move(pos, 1.5)
        if pos <= obstacle_pos <= next_pos:
            print(
                f"Warning: obstacle at {obstacle_pos:.2f} m is on the next step "
                f"({pos:.2f} m -> {next_pos:.2f} m)."
            )
            break

        pos = next_pos
        battery -= 5
        positions.append(pos)
        print(f"Status: Moving | Pos: {pos:.2f} m | Battery: {battery:.1f}%")
        time.sleep(1.0)

    print(f"system shutdown | Stop: {pos:.2f} m | Battery: {battery:.1f}%")
    plot_trajectory(positions, obstacle_pos)


def plot_trajectory(positions, obstacle_pos):
    """绘制实际轨迹和障碍物位置，保存并显示图形。"""
    steps = range(len(positions))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(steps, positions, marker="o", label="Robot position")
    ax.axhline(
        obstacle_pos,
        color="tab:red",
        linestyle="--",
        label=f"Obstacle at {obstacle_pos:g} m",
    )
    ax.scatter(
        steps[-1], positions[-1], color="tab:orange", zorder=3, label="Stop position"
    )
    ax.set(
        title="Robot obstacle simulation",
        xlabel="Completed steps",
        ylabel="Position (m)",
    )
    ax.set_xticks(steps)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()

    figure_path = Path(__file__).with_name("robot_trajectory.png")
    fig.savefig(figure_path, dpi=150)
    print(f"Figure saved: {figure_path}")
    plt.show()


if __name__ == "__main__":
    main()
