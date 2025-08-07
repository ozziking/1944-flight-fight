import pygame
import random
import math
import os

# 初始化Pygame
pygame.init()

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# 创建游戏窗口
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("太空射击游戏")
clock = pygame.time.Clock()

# 创建资源文件夹
if not os.path.exists('assets'):
    os.makedirs('assets')

# 游戏类
class Player:
    def __init__(self):
        self.width = 50
        self.height = 50
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - self.height - 20
        self.speed = 5
        self.health = 100
        self.score = 0
        
    def draw(self, surface):
        # 绘制玩家飞船
        pygame.draw.polygon(surface, BLUE, [
            (self.x + self.width // 2, self.y),
            (self.x, self.y + self.height),
            (self.x + self.width // 4, self.y + self.height - 10),
            (self.x + 3 * self.width // 4, self.y + self.height - 10),
            (self.x + self.width, self.y + self.height)
        ])
        pygame.draw.rect(surface, WHITE, (self.x + self.width // 4, self.y + self.height - 10, self.width // 2, 10))
        
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < SCREEN_WIDTH - self.width:
            self.x += self.speed
            
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 4
        self.height = 10
        self.speed = 7
        
    def update(self):
        self.y -= self.speed
        
    def draw(self, surface):
        pygame.draw.rect(surface, YELLOW, (self.x, self.y, self.width, self.height))
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        
    def is_off_screen(self):
        return self.y < 0

class Enemy:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = random.randint(0, SCREEN_WIDTH - self.width)
        self.y = -self.height
        self.speed = random.uniform(1, 3)
        
    def update(self):
        self.y += self.speed
        
    def draw(self, surface):
        # 绘制敌机
        pygame.draw.polygon(surface, RED, [
            (self.x + self.width // 2, self.y + self.height),
            (self.x, self.y),
            (self.x + self.width // 4, self.y + 10),
            (self.x + 3 * self.width // 4, self.y + 10),
            (self.x + self.width, self.y)
        ])
        pygame.draw.rect(surface, WHITE, (self.x + self.width // 4, self.y + 10, self.width // 2, 10))
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class Explosion:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 20
        self.max_radius = 40
        self.growth_rate = 2
        
    def update(self):
        self.radius += self.growth_rate
        return self.radius < self.max_radius
        
    def draw(self, surface):
        pygame.draw.circle(surface, YELLOW, (self.x, self.y), self.radius)
        pygame.draw.circle(surface, RED, (self.x, self.y), self.radius - 5)

class PowerUp:
    def __init__(self):
        self.width = 20
        self.height = 20
        self.x = random.randint(0, SCREEN_WIDTH - self.width)
        self.y = -self.height
        self.speed = 2
        self.type = random.choice(['health', 'speed'])
        
    def update(self):
        self.y += self.speed
        
    def draw(self, surface):
        color = GREEN if self.type == 'health' else BLUE
        pygame.draw.rect(surface, color, (self.x, self.y, self.width, self.height))
        # 绘制图标
        if self.type == 'health':
            pygame.draw.circle(surface, WHITE, (self.x + 10, self.y + 10), 5)
        else:
            pygame.draw.polygon(surface, WHITE, [
                (self.x + 10, self.y + 5),
                (self.x + 15, self.y + 15),
                (self.x + 5, self.y + 15)
            ])
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

# 简单音效系统
class SimpleSoundSystem:
    def __init__(self):
        self.sounds = {}
        self.create_sounds()
        
    def create_sounds(self):
        # 创建简单的音效（使用pygame的基本功能）
        sample_rate = 44100
        duration = 0.1
        
        # 射击音效 - 简单的蜂鸣声
        shoot_sound = pygame.mixer.Sound(buffer=pygame.sndarray.make_sound(
            pygame.surfarray.pixels3d(pygame.Surface((100, 1)))
        ))
        self.sounds['shoot'] = shoot_sound
        
        # 爆炸音效
        explosion_sound = pygame.mixer.Sound(buffer=pygame.sndarray.make_sound(
            pygame.surfarray.pixels3d(pygame.Surface((200, 1)))
        ))
        self.sounds['explosion'] = explosion_sound
        
        # 道具音效
        powerup_sound = pygame.mixer.Sound(buffer=pygame.sndarray.make_sound(
            pygame.surfarray.pixels3d(pygame.Surface((150, 1)))
        ))
        self.sounds['powerup'] = powerup_sound
        
    def play(self, sound_name):
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass  # 如果音效播放失败，静默处理

# 游戏状态类
class GameState:
    def __init__(self):
        self.player = Player()
        self.bullets = []
        self.enemies = []
        self.explosions = []
        self.powerups = []
        self.sounds = SimpleSoundSystem()
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.game_over = False
        self.paused = False
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.shoot()
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif event.key == pygame.K_r and self.game_over:
                    self.reset_game()
        return True
        
    def shoot(self):
        bullet = Bullet(self.player.x + self.player.width // 2 - 2, self.player.y)
        self.bullets.append(bullet)
        self.sounds.play('shoot')
        
    def update(self):
        if self.paused or self.game_over:
            return
            
        keys = pygame.key.get_pressed()
        self.player.move(keys)
        
        # 更新子弹
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
                
        # 生成敌人
        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= 60:  # 每60帧生成一个敌人
            self.enemies.append(Enemy())
            self.enemy_spawn_timer = 0
            
        # 生成道具
        self.powerup_spawn_timer += 1
        if self.powerup_spawn_timer >= 300:  # 每300帧生成一个道具
            self.powerups.append(PowerUp())
            self.powerup_spawn_timer = 0
            
        # 更新敌人
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.is_off_screen():
                self.enemies.remove(enemy)
                
        # 更新道具
        for powerup in self.powerups[:]:
            powerup.update()
            if powerup.is_off_screen():
                self.powerups.remove(powerup)
                
        # 更新爆炸效果
        for explosion in self.explosions[:]:
            if not explosion.update():
                self.explosions.remove(explosion)
                
        # 碰撞检测
        self.check_collisions()
        
    def check_collisions(self):
        # 子弹与敌人碰撞
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.player.score += 10
                    self.explosions.append(Explosion(enemy.x + enemy.width // 2, enemy.y + enemy.height // 2))
                    self.sounds.play('explosion')
                    break
                    
        # 玩家与敌人碰撞
        for enemy in self.enemies[:]:
            if self.player.get_rect().colliderect(enemy.get_rect()):
                self.enemies.remove(enemy)
                self.player.health -= 20
                self.explosions.append(Explosion(enemy.x + enemy.width // 2, enemy.y + enemy.height // 2))
                self.sounds.play('explosion')
                
        # 玩家与道具碰撞
        for powerup in self.powerups[:]:
            if self.player.get_rect().colliderect(powerup.get_rect()):
                self.powerups.remove(powerup)
                if powerup.type == 'health':
                    self.player.health = min(100, self.player.health + 30)
                else:  # speed
                    self.player.speed = min(8, self.player.speed + 1)
                self.sounds.play('powerup')
                
        # 检查游戏结束
        if self.player.health <= 0:
            self.game_over = True
            
    def draw(self):
        screen.fill(BLACK)
        
        # 绘制星星背景
        for i in range(50):
            x = (i * 37) % SCREEN_WIDTH
            y = (i * 73) % SCREEN_HEIGHT
            pygame.draw.circle(screen, WHITE, (x, y), 1)
            
        # 绘制游戏对象
        self.player.draw(screen)
        
        for bullet in self.bullets:
            bullet.draw(screen)
            
        for enemy in self.enemies:
            enemy.draw(screen)
            
        for powerup in self.powerups:
            powerup.draw(screen)
            
        for explosion in self.explosions:
            explosion.draw(screen)
            
        # 绘制UI
        self.draw_ui()
        
        pygame.display.flip()
        
    def draw_ui(self):
        font = pygame.font.Font(None, 36)
        
        # 绘制分数
        score_text = font.render(f"分数: {self.player.score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        # 绘制生命值
        health_text = font.render(f"生命: {self.player.health}", True, WHITE)
        screen.blit(health_text, (10, 50))
        
        # 绘制生命值条
        health_bar_width = 200
        health_bar_height = 20
        health_percentage = self.player.health / 100
        pygame.draw.rect(screen, RED, (10, 80, health_bar_width, health_bar_height))
        pygame.draw.rect(screen, GREEN, (10, 80, health_bar_width * health_percentage, health_bar_height))
        
        # 绘制速度
        speed_text = font.render(f"速度: {self.player.speed}", True, WHITE)
        screen.blit(speed_text, (10, 110))
        
        # 游戏结束或暂停显示
        if self.game_over:
            game_over_text = font.render("游戏结束! 按R重新开始", True, RED)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(game_over_text, text_rect)
        elif self.paused:
            pause_text = font.render("游戏暂停 - 按P继续", True, YELLOW)
            text_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(pause_text, text_rect)
        else:
            # 绘制控制说明
            controls_font = pygame.font.Font(None, 24)
            controls = [
                "控制说明:",
                "方向键 - 移动",
                "空格键 - 射击",
                "P键 - 暂停",
                "R键 - 重新开始"
            ]
            for i, control in enumerate(controls):
                control_text = controls_font.render(control, True, WHITE)
                screen.blit(control_text, (SCREEN_WIDTH - 200, 10 + i * 25))
                
    def reset_game(self):
        self.player = Player()
        self.bullets = []
        self.enemies = []
        self.explosions = []
        self.powerups = []
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.game_over = False
        self.paused = False

# 主游戏循环
def main():
    game_state = GameState()
    running = True
    
    while running:
        running = game_state.handle_events()
        game_state.update()
        game_state.draw()
        clock.tick(FPS)
        
    pygame.quit()

if __name__ == "__main__":
    main()