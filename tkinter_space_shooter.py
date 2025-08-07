import tkinter as tk
from tkinter import messagebox
import random
import math
import time

class SpaceShooter:
    def __init__(self, root):
        self.root = root
        self.root.title("太空射击游戏")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # 游戏变量
        self.canvas_width = 800
        self.canvas_height = 600
        self.game_running = True
        self.paused = False
        
        # 玩家变量
        self.player_x = self.canvas_width // 2
        self.player_y = self.canvas_height - 50
        self.player_width = 50
        self.player_height = 50
        self.player_speed = 5
        self.player_health = 100
        self.player_score = 0
        
        # 游戏对象列表
        self.bullets = []
        self.enemies = []
        self.explosions = []
        self.powerups = []
        
        # 计时器
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        
        # 创建画布
        self.canvas = tk.Canvas(root, width=self.canvas_width, height=self.canvas_height, 
                               bg='black', highlightthickness=0)
        self.canvas.pack()
        
        # 绑定按键事件
        self.root.bind('<KeyPress>', self.on_key_press)
        self.root.bind('<KeyRelease>', self.on_key_release)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # 按键状态
        self.keys_pressed = set()
        
        # 创建UI元素
        self.create_ui()
        
        # 开始游戏循环
        self.game_loop()
        
    def create_ui(self):
        # 创建玩家飞船
        self.player = self.canvas.create_polygon(
            self.player_x, self.player_y,
            self.player_x - 25, self.player_y + 50,
            self.player_x - 12, self.player_y + 40,
            self.player_x + 12, self.player_y + 40,
            self.player_x + 25, self.player_y + 50,
            fill='blue', outline='white', width=2
        )
        
        # 创建UI文本
        self.score_text = self.canvas.create_text(10, 10, anchor='nw', 
                                                 text="分数: 0", fill='white', font=('Arial', 16))
        self.health_text = self.canvas.create_text(10, 40, anchor='nw', 
                                                  text="生命: 100", fill='white', font=('Arial', 16))
        
        # 创建生命值条
        self.health_bar_bg = self.canvas.create_rectangle(10, 70, 210, 90, fill='red', outline='white')
        self.health_bar = self.canvas.create_rectangle(10, 70, 210, 90, fill='green', outline='white')
        
        # 创建控制说明
        controls = [
            "控制说明:",
            "方向键 - 移动",
            "空格键 - 射击",
            "P键 - 暂停",
            "R键 - 重新开始"
        ]
        
        for i, control in enumerate(controls):
            self.canvas.create_text(self.canvas_width - 200, 10 + i * 25, anchor='nw',
                                   text=control, fill='white', font=('Arial', 12))
        
    def on_key_press(self, event):
        key = event.keysym.lower()
        self.keys_pressed.add(key)
        
        if key == 'space':
            self.shoot()
        elif key == 'p':
            self.paused = not self.paused
        elif key == 'r' and not self.game_running:
            self.reset_game()
            
    def on_key_release(self, event):
        key = event.keysym.lower()
        self.keys_pressed.discard(key)
        
    def on_closing(self):
        self.game_running = False
        self.root.quit()
        
    def shoot(self):
        if not self.game_running or self.paused:
            return
            
        bullet_x = self.player_x
        bullet_y = self.player_y
        bullet = {
            'x': bullet_x,
            'y': bullet_y,
            'width': 4,
            'height': 10,
            'speed': 7,
            'id': self.canvas.create_rectangle(bullet_x-2, bullet_y, bullet_x+2, bullet_y+10, 
                                             fill='yellow', outline='white')
        }
        self.bullets.append(bullet)
        
    def create_enemy(self):
        enemy_x = random.randint(0, self.canvas_width - 40)
        enemy = {
            'x': enemy_x,
            'y': -40,
            'width': 40,
            'height': 40,
            'speed': random.uniform(1, 3),
            'id': self.canvas.create_polygon(
                enemy_x + 20, enemy_x,
                enemy_x, enemy_x + 40,
                enemy_x + 10, enemy_x + 30,
                enemy_x + 30, enemy_x + 30,
                enemy_x + 40, enemy_x + 40,
                fill='red', outline='white', width=2
            )
        }
        self.enemies.append(enemy)
        
    def create_powerup(self):
        powerup_x = random.randint(0, self.canvas_width - 20)
        powerup_type = random.choice(['health', 'speed'])
        color = 'green' if powerup_type == 'health' else 'blue'
        
        powerup = {
            'x': powerup_x,
            'y': -20,
            'width': 20,
            'height': 20,
            'speed': 2,
            'type': powerup_type,
            'id': self.canvas.create_rectangle(powerup_x, powerup_x, powerup_x+20, powerup_x+20,
                                             fill=color, outline='white', width=2)
        }
        self.powerups.append(powerup)
        
    def create_explosion(self, x, y):
        explosion = {
            'x': x,
            'y': y,
            'radius': 20,
            'max_radius': 40,
            'growth_rate': 2,
            'id': self.canvas.create_oval(x-20, y-20, x+20, y+20, fill='yellow', outline='red', width=3)
        }
        self.explosions.append(explosion)
        
    def update_player(self):
        if 'left' in self.keys_pressed and self.player_x > 25:
            self.player_x -= self.player_speed
        if 'right' in self.keys_pressed and self.player_x < self.canvas_width - 25:
            self.player_x += self.player_speed
            
        # 更新玩家位置
        self.canvas.coords(self.player,
                          self.player_x, self.player_y,
                          self.player_x - 25, self.player_y + 50,
                          self.player_x - 12, self.player_y + 40,
                          self.player_x + 12, self.player_y + 40,
                          self.player_x + 25, self.player_y + 50)
                          
    def update_bullets(self):
        for bullet in self.bullets[:]:
            bullet['y'] -= bullet['speed']
            self.canvas.coords(bullet['id'], bullet['x']-2, bullet['y'], 
                              bullet['x']+2, bullet['y']+10)
            
            if bullet['y'] < 0:
                self.canvas.delete(bullet['id'])
                self.bullets.remove(bullet)
                
    def update_enemies(self):
        for enemy in self.enemies[:]:
            enemy['y'] += enemy['speed']
            self.canvas.coords(enemy['id'],
                              enemy['x'] + 20, enemy['y'],
                              enemy['x'], enemy['y'] + 40,
                              enemy['x'] + 10, enemy['y'] + 30,
                              enemy['x'] + 30, enemy['y'] + 30,
                              enemy['x'] + 40, enemy['y'] + 40)
            
            if enemy['y'] > self.canvas_height:
                self.canvas.delete(enemy['id'])
                self.enemies.remove(enemy)
                
    def update_powerups(self):
        for powerup in self.powerups[:]:
            powerup['y'] += powerup['speed']
            self.canvas.coords(powerup['id'], powerup['x'], powerup['y'],
                              powerup['x']+20, powerup['y']+20)
            
            if powerup['y'] > self.canvas_height:
                self.canvas.delete(powerup['id'])
                self.powerups.remove(powerup)
                
    def update_explosions(self):
        for explosion in self.explosions[:]:
            explosion['radius'] += explosion['growth_rate']
            self.canvas.coords(explosion['id'],
                              explosion['x'] - explosion['radius'], explosion['y'] - explosion['radius'],
                              explosion['x'] + explosion['radius'], explosion['y'] + explosion['radius'])
            
            if explosion['radius'] >= explosion['max_radius']:
                self.canvas.delete(explosion['id'])
                self.explosions.remove(explosion)
                
    def check_collisions(self):
        # 子弹与敌人碰撞
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if (bullet['x'] < enemy['x'] + enemy['width'] and
                    bullet['x'] + bullet['width'] > enemy['x'] and
                    bullet['y'] < enemy['y'] + enemy['height'] and
                    bullet['y'] + bullet['height'] > enemy['y']):
                    
                    self.canvas.delete(bullet['id'])
                    self.canvas.delete(enemy['id'])
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.player_score += 10
                    self.create_explosion(enemy['x'] + enemy['width']//2, enemy['y'] + enemy['height']//2)
                    break
                    
        # 玩家与敌人碰撞
        for enemy in self.enemies[:]:
            if (self.player_x - 25 < enemy['x'] + enemy['width'] and
                self.player_x + 25 > enemy['x'] and
                self.player_y < enemy['y'] + enemy['height'] and
                self.player_y + 50 > enemy['y']):
                
                self.canvas.delete(enemy['id'])
                self.enemies.remove(enemy)
                self.player_health -= 20
                self.create_explosion(enemy['x'] + enemy['width']//2, enemy['y'] + enemy['height']//2)
                
        # 玩家与道具碰撞
        for powerup in self.powerups[:]:
            if (self.player_x - 25 < powerup['x'] + powerup['width'] and
                self.player_x + 25 > powerup['x'] and
                self.player_y < powerup['y'] + powerup['height'] and
                self.player_y + 50 > powerup['y']):
                
                self.canvas.delete(powerup['id'])
                self.powerups.remove(powerup)
                if powerup['type'] == 'health':
                    self.player_health = min(100, self.player_health + 30)
                else:  # speed
                    self.player_speed = min(8, self.player_speed + 1)
                    
    def update_ui(self):
        # 更新分数
        self.canvas.itemconfig(self.score_text, text=f"分数: {self.player_score}")
        
        # 更新生命值
        self.canvas.itemconfig(self.health_text, text=f"生命: {self.player_health}")
        
        # 更新生命值条
        health_percentage = self.player_health / 100
        health_width = int(200 * health_percentage)
        self.canvas.coords(self.health_bar, 10, 70, 10 + health_width, 90)
        
        # 检查游戏结束
        if self.player_health <= 0:
            self.game_running = False
            messagebox.showinfo("游戏结束", f"游戏结束！\n最终分数: {self.player_score}\n按R键重新开始")
            
    def reset_game(self):
        # 清除所有游戏对象
        for bullet in self.bullets:
            self.canvas.delete(bullet['id'])
        for enemy in self.enemies:
            self.canvas.delete(enemy['id'])
        for powerup in self.powerups:
            self.canvas.delete(powerup['id'])
        for explosion in self.explosions:
            self.canvas.delete(explosion['id'])
            
        # 重置游戏状态
        self.bullets = []
        self.enemies = []
        self.explosions = []
        self.powerups = []
        self.player_x = self.canvas_width // 2
        self.player_y = self.canvas_height - 50
        self.player_health = 100
        self.player_score = 0
        self.player_speed = 5
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.game_running = True
        self.paused = False
        
        # 重置玩家位置
        self.canvas.coords(self.player,
                          self.player_x, self.player_y,
                          self.player_x - 25, self.player_y + 50,
                          self.player_x - 12, self.player_y + 40,
                          self.player_x + 12, self.player_y + 40,
                          self.player_x + 25, self.player_y + 50)
                          
    def game_loop(self):
        if self.game_running and not self.paused:
            # 更新玩家
            self.update_player()
            
            # 更新游戏对象
            self.update_bullets()
            self.update_enemies()
            self.update_powerups()
            self.update_explosions()
            
            # 生成敌人
            self.enemy_spawn_timer += 1
            if self.enemy_spawn_timer >= 60:
                self.create_enemy()
                self.enemy_spawn_timer = 0
                
            # 生成道具
            self.powerup_spawn_timer += 1
            if self.powerup_spawn_timer >= 300:
                self.create_powerup()
                self.powerup_spawn_timer = 0
                
            # 碰撞检测
            self.check_collisions()
            
            # 更新UI
            self.update_ui()
            
        # 继续游戏循环
        self.root.after(16, self.game_loop)  # 约60FPS

def main():
    root = tk.Tk()
    game = SpaceShooter(root)
    root.mainloop()

if __name__ == "__main__":
    main()