from modelscope.hub.snapshot_download import snapshot_download

print("正在从阿里云 ModelScope 下载模型，速度极快，请稍候...")
# 下载 SVD-XT 模型
model_dir = snapshot_download('AI-ModelScope/stable-video-diffusion-img2vid-xt')

print(f"\n==================================================")
print(f"模型已下载成功！本地路径为：")
print(f"{model_dir}")
print(f"==================================================")