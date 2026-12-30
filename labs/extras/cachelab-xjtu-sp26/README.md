# 第 6 章选修 · 西安交通大学多级 Cache Lab

[2026 春课程主页](https://xjtu-ics.github.io/sp-2026/) · [实验导读和缓存基础](https://xjtu-ics.github.io/sp-2026/labs/lab4/) · [4A 模拟器](https://xjtu-ics.github.io/sp-2026/labs/lab4A/) · [4B 性能优化](https://xjtu-ics.github.io/sp-2026/labs/lab4B/) · [固定版本](https://github.com/xjtu-ics/cachelab-sp26/tree/d12792fb82dcfbb84e8feed3637083d2b71d407c)

建议先完成教材版 Cache Lab。优先做 4A，4B 与教材矩阵转置有重合，可以按需复习。
进入 src/ 后，先读 cachelab.h 和 4A 的缓存层级、替换与数据管理约定，再编辑 cache-impl.c。
从 traces-l1-basic/ 中挑一条手算命中和驱逐。用 traces-l2-basic/、traces-l3-basic/ 观察下层驱逐怎样影响上层。
再跑混合、数据密集和真实负载测试。4B 的入口是 trans.c，需要 Valgrind。

```bash
cd src
make csim
./test-csim
# 需要 4B 与综合评分时再运行
make
make grade
```

以上在 x86-64 Linux 运行。初始代码留空，先检查工具能否启动。包内共 33 份轨迹，
4A 的 L1、L2、L3 分别占 400、50、50 分。请使用本目录自己的参考程序与评分器。
如果正确的转置得到 0 次缺失，先检查 Valgrind 轨迹和 test-trans.c 的地址过滤。
