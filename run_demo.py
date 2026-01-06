import zmq
import json
import torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import load_image, export_to_video
from modelscope import snapshot_download
import os

# --- 初始化 AI 模型 (只做一次) ---
print("[Python Server] 正在加载模型到 5080...")
model_path = snapshot_download('AI-ModelScope/stable-video-diffusion-img2vid-xt')
pipe = StableVideoDiffusionPipeline.from_pretrained(model_path, torch_dtype=torch.float16, variant="fp16")
pipe.enable_model_cpu_offload()

# 准备底图
image_path = "input.jpg" # 确保目录下有这张图
if not os.path.exists(image_path):
    print("缺图！")
    exit()
base_image = load_image(image_path).resize((1024, 576))

# --- 初始化网络服务 ---
context = zmq.Context()
socket = context.socket(zmq.REP) # 响应端
socket.bind("tcp://*:5555")

print("[Python Server] World Model 服务已就绪，等待 C++ 调度器指令...")

while True:
    # 1. 等待 C++ 的指令
    message = socket.recv()
    data = json.loads(message)
    
    speed = data['speed']
    frame_id = data['id']
    
    print(f"[Python] 收到 C++ 指令: 帧号={frame_id}, 仿真车速={speed} km/h")

    # 2. 核心逻辑：将 C++ 的物理参数(车速) 映射为 AI 的生成参数(Motion Bucket)
    # 车速越快(150)，bucket_id 越大(180)，画面越剧烈
    # 车速越慢(0)，bucket_id 越小(20)，画面几乎静止
    # 这是一个简单的线性映射算法
    motion_id = int(speed * 1.2) + 20 
    if motion_id > 255: motion_id = 255
    
    print(f"[Python] 正在生成视频片段... Motion ID 设为: {motion_id}")

    # 3. 执行生成
    generator = torch.manual_seed(42)
    frames = pipe(
        base_image, 
        decode_chunk_size=2,
        generator=generator, 
        motion_bucket_id=motion_id, # <--- 关键点：由 C++ 控制
        noise_aug_strength=0.1,
        num_frames=10 # 为了演示快一点，只生成10帧
    ).frames[0]

    # 4. 保存这一帧的结果
    filename = f"output/frame_{frame_id:04d}.mp4"
    os.makedirs("output", exist_ok=True)
    export_to_video(frames, filename, fps=8)

    # 5. 告诉 C++：我干完了，你可以跑下一帧了
    socket.send(b"OK")
    print(f"[Python] 视频已保存: {filename}\n")