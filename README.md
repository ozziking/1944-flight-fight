# 太空射击游戏

一个使用Python和Pygame开发的经典打飞机游戏，包含完整的UI界面和音效系统。

## 游戏特性

- 🚀 流畅的飞船控制
- 🎯 精确的射击系统
- 💥 爆炸效果和粒子系统
- 🎵 完整的音效系统
- ⚡ 道具系统（生命值恢复和速度提升）
- 📊 实时UI显示（分数、生命值、速度）
- ⏸️ 暂停功能
- 🎮 游戏结束和重新开始

## 版本说明

### 完整版 (需要numpy)
- `space_shooter.py` - 完整版本，包含高级音效系统
- `sound_system.py` - 使用numpy生成的真实音效

### 简化版 (仅需pygame)
- `simple_space_shooter.py` - 简化版本，只使用pygame基本功能

### 基础版 (仅需tkinter)
- `tkinter_space_shooter.py` - 基础版本，使用tkinter图形界面，无需额外依赖

## 安装依赖

### 完整版
```bash
pip install -r requirements.txt
```

### 简化版
```bash
pip install pygame
```

### 基础版
```bash
# 无需安装额外依赖，tkinter已包含在Python标准库中
```

## 运行游戏

### 完整版
```bash
python space_shooter.py
```

### 简化版
```bash
python simple_space_shooter.py
```

### 基础版
```bash
python tkinter_space_shooter.py
```

## 游戏控制

- **方向键** - 控制飞船左右移动
- **空格键** - 发射子弹
- **P键** - 暂停/继续游戏
- **R键** - 游戏结束时重新开始

## 游戏规则

1. 使用方向键移动飞船，避开红色敌机
2. 按空格键射击，击毁敌机获得分数
3. 收集绿色道具恢复生命值，蓝色道具提升速度
4. 生命值降至0时游戏结束
5. 尽可能获得高分！

## 技术特性

- **音效系统**: 使用numpy生成真实的游戏音效
- **碰撞检测**: 精确的矩形碰撞检测
- **粒子效果**: 爆炸动画效果
- **UI系统**: 实时显示游戏状态
- **道具系统**: 多样化的游戏道具

## 文件结构

```
├── space_shooter.py         # 完整版主游戏文件
├── simple_space_shooter.py  # 简化版游戏文件
├── tkinter_space_shooter.py # 基础版游戏文件
├── sound_system.py          # 高级音效系统
├── requirements.txt         # 完整版依赖包列表
└── README.md               # 说明文档
```

## 系统要求

### 完整版
- Python 3.7+
- Pygame 2.5.2
- NumPy 1.24.3

### 简化版
- Python 3.7+
- Pygame 2.5.2

### 基础版
- Python 3.7+ (包含tkinter)

享受游戏吧！🎮