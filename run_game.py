#!/usr/bin/env python3
"""
太空射击游戏启动器
选择要运行的版本
"""

import sys
import subprocess
import os

def check_module(module_name):
    """检查模块是否可用"""
    try:
        __import__(module_name)
        return True
    except ImportError:
        return False

def run_game(version):
    """运行指定版本的游戏"""
    if version == "tkinter":
        print("启动基础版游戏 (tkinter)...")
        subprocess.run([sys.executable, "tkinter_space_shooter.py"])
    elif version == "simple":
        if check_module("pygame"):
            print("启动简化版游戏 (pygame)...")
            subprocess.run([sys.executable, "simple_space_shooter.py"])
        else:
            print("错误: 需要安装pygame")
            print("运行: pip install pygame")
    elif version == "full":
        if check_module("pygame") and check_module("numpy"):
            print("启动完整版游戏 (pygame + numpy)...")
            subprocess.run([sys.executable, "space_shooter.py"])
        else:
            print("错误: 需要安装pygame和numpy")
            print("运行: pip install -r requirements.txt")
    else:
        print("无效的选择")

def main():
    print("=" * 50)
    print("太空射击游戏启动器")
    print("=" * 50)
    print()
    
    # 检查可用版本
    versions = []
    
    print("可用版本:")
    print("1. 基础版 (tkinter) - 无需额外依赖")
    versions.append("tkinter")
    
    if check_module("pygame"):
        print("2. 简化版 (pygame) - 已安装")
        versions.append("simple")
    else:
        print("2. 简化版 (pygame) - 需要安装: pip install pygame")
    
    if check_module("pygame") and check_module("numpy"):
        print("3. 完整版 (pygame + numpy) - 已安装")
        versions.append("full")
    else:
        print("3. 完整版 (pygame + numpy) - 需要安装: pip install -r requirements.txt")
    
    print()
    
    # 获取用户选择
    while True:
        try:
            choice = input("请选择版本 (1-3): ").strip()
            if choice in ['1', '2', '3']:
                index = int(choice) - 1
                if index < len(versions):
                    run_game(versions[index])
                    break
                else:
                    print("该版本不可用，请选择其他版本")
            else:
                print("请输入1-3之间的数字")
        except KeyboardInterrupt:
            print("\n退出游戏")
            break
        except ValueError:
            print("请输入有效的数字")

if __name__ == "__main__":
    main()