"""
综合案例：愤怒的小鸟（pygame 学习版）

学习内容：
1. 使用 pygame 创建图形化窗口
2. 使用类和对象描述小鸟、猪和游戏场景
3. 体验事件处理、动画更新和碰撞检测
4. 把面向对象和小游戏逻辑结合起来

知识介绍：
1. 什么是 pygame
   pygame 是一个常见的 Python 游戏开发库，
   适合做 2D 小游戏和图形化练习。

2. 为什么要做图形化综合案例
   前面学过类、对象、继承、函数和条件判断后，
   可以通过小游戏把这些知识组合起来。

3. 这个案例包含什么
   - 小鸟待命和发射
   - 猪的生命值显示
   - 简单重力和碰撞检测
   - 游戏胜利和重新开始

应用场景：
1. Python 图形化学习
2. pygame 入门练习
3. 面向对象综合案例练习

运行前请先安装：
pip install pygame

操作说明：
1. 按空格键发射小鸟
2. 按 R 键重新开始
3. 点击窗口右上角可以退出游戏
"""

from __future__ import annotations

import sys

try:
    import pygame
except ImportError:  # pragma: no cover - 方便本地未安装时给出提示
    pygame = None


WIDTH = 900
HEIGHT = 500
GROUND_Y = 420
FPS = 60

SKY_BLUE = (190, 235, 255)
GRASS_GREEN = (110, 200, 100)
DIRT_BROWN = (168, 116, 78)
RED = (220, 60, 60)
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
GREEN = (90, 180, 90)
DARK_GREEN = (40, 120, 40)
BROWN = (130, 90, 60)
YELLOW = (255, 210, 70)


class Bird:
    """小鸟基类。"""

    def __init__(self, x: int, y: int) -> None:
        self.start_x = x
        self.start_y = y
        self.radius = 20
        self.reset()

    def reset(self) -> None:
        """重置小鸟状态。"""
        self.x = float(self.start_x)
        self.y = float(self.start_y)
        self.vx = 0.0
        self.vy = 0.0
        self.gravity = 0.45
        self.is_flying = False
        self.has_landed = False

    def launch(self) -> None:
        """发射小鸟。"""
        if self.is_flying or self.has_landed:
            return

        self.is_flying = True
        self.vx = 10
        self.vy = -11

    def update(self) -> None:
        """更新小鸟位置。"""
        if not self.is_flying:
            return

        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity

        if self.y + self.radius >= GROUND_Y:
            self.y = GROUND_Y - self.radius
            self.is_flying = False
            self.has_landed = True

    def draw(self, screen: pygame.Surface) -> None:
        """绘制小鸟。"""
        center = (int(self.x), int(self.y))
        pygame.draw.circle(screen, RED, center, self.radius)
        pygame.draw.circle(screen, WHITE, (int(self.x + 7), int(self.y - 5)), 6)
        pygame.draw.circle(screen, BLACK, (int(self.x + 9), int(self.y - 5)), 2)
        pygame.draw.polygon(
            screen,
            YELLOW,
            [
                (int(self.x + 16), int(self.y)),
                (int(self.x + 30), int(self.y - 4)),
                (int(self.x + 30), int(self.y + 4)),
            ],
        )

    def get_rect(self) -> pygame.Rect:
        """返回碰撞矩形。"""
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2,
        )


class Pig:
    """猪猪敌人。"""

    def __init__(self, x: int, y: int, health: int) -> None:
        self.x = x
        self.y = y
        self.size = 50
        self.max_health = health
        self.health = health
        self.is_alive = True

    def take_damage(self, damage: int) -> None:
        """猪受到伤害。"""
        if not self.is_alive:
            return

        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_alive = False

    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """绘制猪和生命值。"""
        if not self.is_alive:
            return

        body_rect = pygame.Rect(self.x, self.y, self.size, self.size)
        pygame.draw.ellipse(screen, GREEN, body_rect)
        pygame.draw.circle(screen, WHITE, (self.x + 16, self.y + 18), 6)
        pygame.draw.circle(screen, WHITE, (self.x + 34, self.y + 18), 6)
        pygame.draw.circle(screen, BLACK, (self.x + 16, self.y + 18), 2)
        pygame.draw.circle(screen, BLACK, (self.x + 34, self.y + 18), 2)
        pygame.draw.ellipse(screen, DARK_GREEN, (self.x + 16, self.y + 28, 18, 12))

        health_text = font.render(f"HP: {self.health}", True, BLACK)
        screen.blit(health_text, (self.x - 4, self.y - 24))

    def get_rect(self) -> pygame.Rect:
        """返回碰撞矩形。"""
        return pygame.Rect(self.x, self.y, self.size, self.size)


class Slingshot:
    """弹弓类。"""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def draw(self, screen: pygame.Surface) -> None:
        """绘制弹弓。"""
        pygame.draw.rect(screen, BROWN, (self.x, self.y - 70, 12, 70))
        pygame.draw.rect(screen, BROWN, (self.x + 35, self.y - 70, 12, 70))
        pygame.draw.line(screen, BLACK, (self.x + 6, self.y - 70), (self.x + 18, self.y - 30), 3)
        pygame.draw.line(screen, BLACK, (self.x + 41, self.y - 70), (self.x + 29, self.y - 30), 3)


class AngryBirdGame:
    """愤怒的小鸟学习版游戏。"""

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("愤怒的小鸟 - pygame 学习版")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("SimHei", 24)
        self.small_font = pygame.font.SysFont("SimHei", 18)
        self.reset()

    def reset(self) -> None:
        """重置游戏。"""
        self.bird = Bird(160, GROUND_Y - 20)
        self.pig = Pig(680, GROUND_Y - 50, 35)
        self.slingshot = Slingshot(120, GROUND_Y)
        self.message = "按空格键发射小鸟，按 R 键重新开始"
        self.game_over = False
        self.damage_done = False

    def handle_events(self) -> None:
        """处理事件。"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.bird.launch()
                    self.message = "小鸟已经发射，观察它是否命中目标"

                if event.key == pygame.K_r:
                    self.reset()

    def check_collision(self) -> None:
        """检查碰撞。"""
        if self.damage_done or not self.pig.is_alive:
            return

        if self.bird.get_rect().colliderect(self.pig.get_rect()):
            self.pig.take_damage(35)
            self.damage_done = True
            self.bird.is_flying = False
            self.message = "命中目标，绿猪被打败了！"
            self.game_over = True

    def update(self) -> None:
        """更新游戏状态。"""
        self.bird.update()
        self.check_collision()

        if self.bird.has_landed and self.pig.is_alive and not self.game_over:
            self.message = "没有命中目标，按 R 键重新开始"
            self.game_over = True

    def draw_background(self) -> None:
        """绘制背景。"""
        self.screen.fill(SKY_BLUE)
        pygame.draw.rect(self.screen, GRASS_GREEN, (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))
        pygame.draw.rect(self.screen, DIRT_BROWN, (0, GROUND_Y + 20, WIDTH, HEIGHT - GROUND_Y - 20))

    def draw_text(self) -> None:
        """绘制文字提示。"""
        title = self.font.render("愤怒的小鸟综合案例", True, BLACK)
        tip = self.small_font.render(self.message, True, BLACK)
        restart = self.small_font.render("操作：空格发射，R 重新开始", True, BLACK)

        self.screen.blit(title, (20, 20))
        self.screen.blit(tip, (20, 60))
        self.screen.blit(restart, (20, 90))

    def draw(self) -> None:
        """绘制整个游戏画面。"""
        self.draw_background()
        self.draw_text()
        self.slingshot.draw(self.screen)
        self.bird.draw(self.screen)
        self.pig.draw(self.screen, self.small_font)
        pygame.display.flip()

    def run(self) -> None:
        """运行游戏主循环。"""
        while True:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()


def main() -> None:
    """程序入口。"""
    if pygame is None:
        print("当前环境未安装 pygame。")
        print("请先执行：pip install pygame")
        return

    game = AngryBirdGame()
    game.run()


if __name__ == "__main__":
    main()
