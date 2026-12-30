# 教材原包的本地自测工具

这两个 Python 3 脚本只在手动运行时调用程序。均从对应实验的 src/ 目录执行。
原始资料见 [CSAPP 官网](https://csapp.cs.cmu.edu/3e/labs.html)。

## Cache Lab

```bash
cd ~/csapp-staging/labs/cachelab-csapp3e/src
make csim test-trans tracegen
python3 ../../study-tools/cache.py
```

保留官方分项和阈值，模拟器 27 分，三种矩阵分别 8、8、10 分。工具会拒绝把零次缺失的有效转置判为满分。
此时先核对 Valgrind 的 trace.tmp、trace.f*、.marker 与 test-trans.c 对地址的筛选。西交大版有自己的评分器。

## Malloc Lab

```bash
cd ~/csapp-staging/labs/malloclab-csapp3e/src
make -B mdriver
./mdriver -a -v -t ../../malloc-traces-community/original
```

11 份社区输入与 config.h 默认文件名一致，供自测，不能代表当前 CMU 校内成绩。

## Proxy Lab

```bash
cd ~/csapp-staging/labs/proxylab-csapp3e/src
python3 ../../study-tools/proxy.py
```

完成代理的基础监听后再运行。仅适用于可信的、自行编写的单进程版本，使用随包监听函数、原有 Makefile 和顶层 .c/.h 文件。
测试器在临时目录构建副本，把两处随包监听地址限制到 127.0.0.1。无需 netstat、killall、Python 2 或开放 EC2 端口。
并发测试让一个连接阻塞后再请求另一资源，缓存测试在 Tiny 退出后再次读取主页。
这是按原包 40/15/15 分项设计的本地检查，直接比较响应正文和测试文件，不等同于校内评分。
若改过监听方式、构建布局或使用多进程，请先另行检查。不要对不可信的代码运行构建或测试。
