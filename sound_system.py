import pygame
import numpy as np
import io
import wave

class SoundSystem:
    def __init__(self):
        self.sounds = {}
        self.create_sounds()
        
    def create_sounds(self):
        # 射击音效 - 高频率的短促声音
        self.sounds['shoot'] = self.create_shoot_sound()
        
        # 爆炸音效 - 低频的爆炸声
        self.sounds['explosion'] = self.create_explosion_sound()
        
        # 道具收集音效 - 愉快的音调
        self.sounds['powerup'] = self.create_powerup_sound()
        
        # 游戏结束音效 - 低沉的音调
        self.sounds['game_over'] = self.create_game_over_sound()
        
    def create_shoot_sound(self):
        # 创建射击音效 - 高频率的短促声音
        sample_rate = 44100
        duration = 0.1
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        
        # 生成高频率的射击声音
        frequency = 800
        audio = np.sin(2 * np.pi * frequency * t) * 0.3
        audio += np.sin(2 * np.pi * frequency * 2 * t) * 0.1
        
        # 添加衰减效果
        decay = np.exp(-t * 10)
        audio *= decay
        
        return self.numpy_to_sound(audio, sample_rate)
        
    def create_explosion_sound(self):
        # 创建爆炸音效 - 低频的爆炸声
        sample_rate = 44100
        duration = 0.3
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        
        # 生成低频爆炸声音
        frequency = 100
        audio = np.sin(2 * np.pi * frequency * t) * 0.5
        audio += np.sin(2 * np.pi * frequency * 0.5 * t) * 0.3
        
        # 添加噪声
        noise = np.random.normal(0, 0.1, len(t))
        audio += noise
        
        # 添加衰减效果
        decay = np.exp(-t * 5)
        audio *= decay
        
        return self.numpy_to_sound(audio, sample_rate)
        
    def create_powerup_sound(self):
        # 创建道具收集音效 - 愉快的音调
        sample_rate = 44100
        duration = 0.2
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        
        # 生成上升的音调
        frequency_start = 400
        frequency_end = 800
        frequency = np.linspace(frequency_start, frequency_end, len(t))
        
        audio = np.sin(2 * np.pi * frequency * t) * 0.4
        
        # 添加谐波
        audio += np.sin(2 * np.pi * frequency * 2 * t) * 0.2
        
        return self.numpy_to_sound(audio, sample_rate)
        
    def create_game_over_sound(self):
        # 创建游戏结束音效 - 低沉的音调
        sample_rate = 44100
        duration = 0.5
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        
        # 生成下降的音调
        frequency_start = 300
        frequency_end = 100
        frequency = np.linspace(frequency_start, frequency_end, len(t))
        
        audio = np.sin(2 * np.pi * frequency * t) * 0.5
        
        # 添加衰减效果
        decay = np.exp(-t * 3)
        audio *= decay
        
        return self.numpy_to_sound(audio, sample_rate)
        
    def numpy_to_sound(self, audio, sample_rate):
        # 将numpy数组转换为pygame声音对象
        # 确保音频在-1到1之间
        audio = np.clip(audio, -1, 1)
        
        # 转换为16位整数
        audio = (audio * 32767).astype(np.int16)
        
        # 创建WAV文件的内存缓冲区
        buffer = io.BytesIO()
        
        with wave.open(buffer, 'wb') as wav_file:
            wav_file.setnchannels(1)  # 单声道
            wav_file.setsampwidth(2)  # 16位
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(audio.tobytes())
            
        buffer.seek(0)
        return pygame.mixer.Sound(buffer)
        
    def play(self, sound_name):
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
            
    def stop_all(self):
        pygame.mixer.stop()