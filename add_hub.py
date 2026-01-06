# 添加了 concatenate_videoclips
from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip, ColorClip, concatenate_videoclips
import os
import glob

# 1. 找到所有片段
files = sorted(glob.glob("output/frame_*.mp4"))
clips = []

# 模拟 C++ 的车速数据 (要和你 C++ 代码里的逻辑对应)
# 假设 25 帧（10个片段）：前5个加速，后5个减速
speeds = [30, 60, 90, 120, 150, 130, 110, 90, 70, 50]

print("正在制作带 HUD 仪表盘的演示视频...")

for i, filename in enumerate(files):
    if i >= len(speeds): break
    
    # 加载片段
    clip = VideoFileClip(filename)
    
    # --- 制作 HUD ---
    speed = speeds[i]
    
    # 1. 速度文字
    txt_speed = TextClip(f"SPEED: {speed} km/h", fontsize=40, color='cyan', font='Arial-Bold')
    txt_speed = txt_speed.set_position((50, 50)).set_duration(clip.duration)
    
    # 2. 状态标签
    status = "ACCELERATING" if i < 5 else "BRAKING"
    color = "green" if i < 5 else "red"
    txt_status = TextClip(f"STATUS: {status}", fontsize=30, color=color, font='Arial-Bold')
    txt_status = txt_status.set_position((50, 100)).set_duration(clip.duration)
    
    # 3. 架构水印 (装逼专用)
    txt_arch = TextClip("ARCH: C++ Scheduler + SVD Hybrid Loop", fontsize=20, color='white', font='Arial')
    txt_arch = txt_arch.set_position(('right', 'bottom')).set_duration(clip.duration)

    # 合成
    video = CompositeVideoClip([clip, txt_speed, txt_status, txt_arch])
    clips.append(video)

# 拼接
final = concatenate_videoclips(clips)
final.write_videofile("demo_with_hud.mp4", fps=12)