# Deterministic-C-Scheduling-for-Generative-World-Models
Title: Hybrid-Sim: Deterministic C++ Scheduling for Generative World Models
Problem: 传统的 World Model 生成视频缺乏物理约束，时序不一致（Hallucination）。
Solution: 提出一种混合架构，利用 C++ 维护刚体动力学状态机，通过 ZeroMQ 实时驱动 SVD 生成环境纹理。
Tech Stack: C++17, ZeroMQ, PyTorch, Diffusers (FP32 VAE), RTX 5080 Optimization.
Result: 实现了长时序一致的自动驾驶场景仿真（Auto-regressive Consistency）。