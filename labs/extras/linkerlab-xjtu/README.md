# 第 7 章 · 西安交通大学 Linker Lab

[2026 春课程主页](https://xjtu-ics.github.io/sp-2026/) · [完整中文讲义](https://xjtu-ics.github.io/sp-2026/labs/lab6/) · [课程 ZIP](https://xjtu-ics.github.io/sp-2026/assets/files/linkerLab.zip) · [固定版本](https://github.com/Qcloud1223/ics-ld-public/tree/7130f7a2730ef7d068ddce79b8c1a0c9cada04e0)

西交大编号 Lab 6，和 CMU 的 Shell Lab 分开。先读教材 7.5–7.8 节，再读讲义中的符号解析、重定位和测试点介绍。
公开仓库的版本早于开课时间，已与课程 ZIP 逐文件核对源文件、构建规则和测试输入。

## 从哪里开始

从本目录进入 src/，这里是上游仓库根目录。先读 src/main.cc 和 src/util.h。
自己的工作集中在 src/resolve.cc（符号解析）和 src/relocation.cc（重定位）。
先预测两个源文件引用同名符号时会选哪个定义，再用 nm 或 readelf -r 检查目标文件。

```bash
cd src
cmake --version
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build
make test0
# 完成各部分后再跑完整测试
make
```

Ubuntu 如缺 CMake，可用 sudo apt install cmake。初始框架有留空部分，能构建和全部通过是两个阶段。
test0、test1 分别测试单文件重定位和直接重定位。test2、test3 检查未定义符号和重复定义。
test4、test5 检查强弱符号和多个弱符号。讲义提示最后两项可能提前通过。
建议再改变目标文件顺序或添加一个自编测试，说明为什么程序仍能得到预期结果。
只做本地测试，无需提交到校内平台。
