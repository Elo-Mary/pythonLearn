import pygame
import random
import math
import sys

# 初始化pygame
pygame.init()

# 设置窗口参数
WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("烟花动画")

# 颜色定义
BLACK = (0, 0, 0)
DEEP_BLUE = (10, 10, 30)  # 深蓝色夜空
WHITE = (255, 255, 255)

# 粒子类
class Particle:
    def __init__(self, x, y, color, size, speed, angle):
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.speed = speed
        self.angle = angle
        self.gravity = 0.1
        self.fade = 2
        self.alpha = 255
    
    def update(self):
        # 计算速度分量
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed + self.gravity
        self.gravity += 0.05
        self.speed *= 0.98
        self.alpha -= self.fade
        
        # 如果粒子太小或透明度为0，标记为死亡
        return self.alpha <= 0 or self.size <= 0
    
    def draw(self, surface):
        if self.alpha > 0:
            # 创建带透明度的颜色
            color_with_alpha = self.color + (self.alpha,)
            pygame.draw.circle(surface, color_with_alpha, (int(self.x), int(self.y)), int(self.size))

# 烟花类
class Firework:
    def __init__(self):
        self.x = random.randint(50, WIDTH - 50)
        self.y = HEIGHT
        self.color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        self.speed = random.uniform(8, 12)
        self.angle = -math.pi / 2  # 向上发射
        self.exploded = False
        self.particles = []
        self.size = 3
    
    def update(self):
        if not self.exploded:
            # 上升阶段
            self.x += math.cos(self.angle) * self.speed
            self.y += math.sin(self.angle) * self.speed
            self.speed -= 0.1  # 减速
            
            # 当速度为0或负数时爆炸
            if self.speed <= 0:
                self.explode()
        else:
            # 爆炸后更新粒子
            alive_particles = []
            for particle in self.particles:
                if not particle.update():
                    alive_particles.append(particle)
            self.particles = alive_particles
    
    def explode(self):
        self.exploded = True
        # 创建爆炸粒子
        particle_count = random.randint(50, 100)
        for _ in range(particle_count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 6)
            size = random.uniform(1, 3)
            particle = Particle(self.x, self.y, self.color, size, speed, angle)
            self.particles.append(particle)
    
    def draw(self, surface):
        if not self.exploded:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), int(self.size))
        else:
            for particle in self.particles:
                particle.draw(surface)
    
    def is_done(self):
        return self.exploded and len(self.particles) == 0

# 主程序
class FireworksSimulator:
    def __init__(self):
        self.fireworks = []
        self.clock = pygame.time.Clock()
        self.fps = 60
    
    def run(self):
        running = True
        while running:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            # 随机生成新烟花
            if random.random() < 0.05:  # 5%概率生成新烟花
                self.fireworks.append(Firework())
            
            # 更新和绘制
            window.fill(DEEP_BLUE)  # 深蓝色背景
            
            # 更新所有烟花
            alive_fireworks = []
            for firework in self.fireworks:
                firework.update()
                firework.draw(window)
                if not firework.is_done():
                    alive_fireworks.append(firework)
            self.fireworks = alive_fireworks
            
            # 更新显示
            pygame.display.flip()
            
            # 控制帧率
            self.clock.tick(self.fps)
        
        # 退出程序
        pygame.quit()
        sys.exit()

# 运行程序
if __name__ == "__main__":
    simulator = FireworksSimulator()
    simulator.run()