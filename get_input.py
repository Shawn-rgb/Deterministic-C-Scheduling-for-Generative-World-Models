import os
import requests
from PIL import Image, ImageDraw
from io import BytesIO

def create_synthetic_road(width=1024, height=576):
    """
    如果下载失败，用代码画一张"仿真风格"的道路图
    """
    print("正在生成合成道路底图...")
    img = Image.new('RGB', (width, height), color='#87CEEB') # 天空蓝
    draw = ImageDraw.Draw(img)
    
    # 1. 地面 (灰色)
    horizon = int(height * 0.45) # 地平线
    draw.rectangle([(0, horizon), (width, height)], fill='#505050')
    
    # 2. 车道线 (透视效果)
    # 中心点
    cx, cy = width // 2, horizon
    
    # 左车道线
    draw.polygon([(cx - 20, cy), (cx - 100, height), (cx - 120, height), (cx - 30, cy)], fill='white')
    # 右车道线
    draw.polygon([(cx + 20, cy), (cx + 100, height), (cx + 120, height), (cx + 30, cy)], fill='white')
    
    # 中间的分道线 (虚线模拟)
    for i in range(0, height - horizon, 40):
        y_start = horizon + i
        y_end = horizon + i + 20
        # 简单的线性透视插值
        w_start = 5 + i * 0.05
        draw.rectangle([(cx - w_start, y_start), (cx + w_start, y_end)], fill='yellow')

    return img

def download_real_road(url, save_path):
    """
    尝试下载真实图片
    """
    try:
        print(f"正在尝试下载真实路测图: {url}...")
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            img = Image.open(BytesIO(response.content))
            # 强制调整为 SVD 喜欢的 1024x576
            img = img.resize((1024, 576), Image.Resampling.LANCZOS)
            img.save(save_path)
            print("下载成功！已保存为真实风格底图。")
            return True
    except Exception as e:
        print(f"下载失败 ({e})，切换到合成模式。")
    return False

# --- 主程序 ---
target_path = "input.jpg"

# 这是一张非常经典的自动驾驶数据集图片 (Cityscapes风格)
# 选用 Wikimedia 源，国内访问相对稳定
real_url = "https://upload.wikimedia.org/wikipedia/commons/2/21/Solid_white_lane_right_line_mark.jpg"

if not download_real_road(real_url, target_path):
    # 如果下载挂了，就自己画一张
    img = create_synthetic_road()
    img.save(target_path)
    print("已生成仿真风格底图。")

print(f"\n✅ 图片准备就绪: {os.path.abspath(target_path)}")
print("请重新运行 run_demo.py 看看效果！")