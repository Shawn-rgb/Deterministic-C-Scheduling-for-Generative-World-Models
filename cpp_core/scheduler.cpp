#include <zmq.h>
#include <string.h>
#include <stdio.h>
#include <unistd.h>
#include <iostream>
#include <cmath>

// 模拟一个简单的车辆物理模型
struct VehicleState {
    double speed; // km/h
    int frame_id;
};

int main(void) {
    std::cout << "[C++ Scheduler] 启动调度核心..." << std::endl;
    std::cout << "[C++ Scheduler] 正在连接 World Model Server..." << std::endl;

    // 1. 初始化 ZeroMQ
    void *context = zmq_ctx_new();
    void *requester = zmq_socket(context, ZMQ_REQ);
    zmq_connect(requester, "tcp://localhost:5555");

    VehicleState car = {0.0, 0};

    // 2. 调度主循环 (模拟 10 帧的仿真)
    for (int i = 0; i < 10; i++) {
        // --- 模拟物理逻辑 ---
        // 前 5 帧加速，后 5 帧减速
        if (i < 5) car.speed += 30.0; 
        else car.speed -= 20.0;
        
        car.frame_id = i;

        printf("[C++ Tick %d] 物理计算完成。当前车速: %.1f km/h. 请求生成视频...\n", i, car.speed);

        // --- 发送指令给 Python ---
        char buffer[256];
        // 我们把车速发过去，告诉 AI：车速越快，画面动静要越大！
        sprintf(buffer, "{\"speed\": %.1f, \"id\": %d}", car.speed, car.frame_id);
        
        zmq_send(requester, buffer, strlen(buffer), 0);

        // --- 等待 Python 生成完成 (同步调度) ---
        char recv_buf[10];
        zmq_recv(requester, recv_buf, 10, 0);
        printf("[C++ Tick %d] 收到 Python 确认: 视频帧已生成。\n\n", i);
        
        // 模拟调度间隔
        sleep(1); 
    }

    zmq_close(requester);
    zmq_ctx_destroy(context);
    return 0;
}