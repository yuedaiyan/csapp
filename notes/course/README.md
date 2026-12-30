# CSAPP · 学习路线

[26 集录像与原版幻灯片](videos.md) · [课堂练习与样卷](../../exercises/course/README.md) · [助教课与工具训练](support.md) · [全部文件与来源](sources.md)

**第一次学习**　打开第 01 讲和 P1，读教材第 1 章。用已有的 hello.c 复述编译过程，再开始 Lab 0。学完第 02 讲补 P4、教材 2.4 和 R01 练习，再写 W01。每个单元可以拆成几次学习。

## 怎样用这张表

- 先按 [2026 秋课表](https://www.cs.cmu.edu/~213/schedule.html) 选主题，点标题看本地 PDF。看录像跟不上翻页时，换用 [2015 同期讲义](videos.md)。相邻讲重复标出的视频只需看一次。
- 读对应小节，先做书中随文练习，再用下方任务验证。W 是配套自测，L 是本地实验。右侧给出建议开始时间，实验可以跨讲完成。
- 例程路径从 `examples/csapp3e/code/` 算起。实验路径从 `labs/` 算起。它们在 AWS 已经单独准备，随身阅读包不重复收录。
- 本地 PDF 保留在 `materials/`。课程资料供个人阅读。请保留忽略规则，个人解答另放私有目录。

## 课程表

| 讲次与 PDF | 教材第三版 | 视频 | 建议开始 / 自测 |
|---|---|---|---|
| [01 系统漫游](materials/lectures/01-overview.pdf) | 1 | [P1](https://www.bilibili.com/video/BV1iW411d7hd/?p=1) | L0 |
| [02 位、字节和整数](materials/lectures/02-bits-bytes-ints.pdf) | 2.1–2.3，再补 2.4 | [P2](https://www.bilibili.com/video/BV1iW411d7hd/?p=2) [P3](https://www.bilibili.com/video/BV1iW411d7hd/?p=3) [P4](https://www.bilibili.com/video/BV1iW411d7hd/?p=4) | L1 · [W01](../../exercises/course/W01.md) |
| [03 机器级程序 Ⅰ · 基础](materials/lectures/03-machine.pdf) | 3.1–3.6 | [P5](https://www.bilibili.com/video/BV1iW411d7hd/?p=5) [P6](https://www.bilibili.com/video/BV1iW411d7hd/?p=6) | — |
| [04 机器级程序 Ⅱ · 控制与调用](materials/lectures/04-machine-beta.pdf) | 3.6–3.7 | [P6](https://www.bilibili.com/video/BV1iW411d7hd/?p=6) [P7](https://www.bilibili.com/video/BV1iW411d7hd/?p=7) | L2 · [W02](../../exercises/course/W02.md) |
| [05 机器级程序 Ⅲ · 数据布局](materials/lectures/05-machine-gamma.pdf) | 3.7–3.9 | [P7](https://www.bilibili.com/video/BV1iW411d7hd/?p=7) [P8](https://www.bilibili.com/video/BV1iW411d7hd/?p=8) | — |
| [06 机器级程序 Ⅳ · 综合](materials/lectures/06-machine-delta.pdf) | 3.10–3.11 | [P9](https://www.bilibili.com/video/BV1iW411d7hd/?p=9) | A · [W03](../../exercises/course/W03.md) |
| [07 链接](materials/lectures/07-linking.pdf) | 7 | [P13](https://www.bilibili.com/video/BV1iW411d7hd/?p=13) | X7 |
| [08 设计与调试](materials/lectures/08-design-debugging.pdf) | 9.10–9.12 预读 | 读本讲 PDF | [W04](../../exercises/course/W04.md) |
| [09 存储器层次结构](materials/lectures/09-memory-hierarchy.pdf) | 6.1–6.3 | [P11](https://www.bilibili.com/video/BV1iW411d7hd/?p=11) | — |
| [10 高速缓存](materials/lectures/10-cache-memories.pdf) | 6.4–6.7 | [P12](https://www.bilibili.com/video/BV1iW411d7hd/?p=12) | L4 · X4 · [W05](../../exercises/course/W05.md) |
| [11 虚拟内存概念](materials/lectures/11-vm-concepts.pdf) | 9.1–9.6 | [P17](https://www.bilibili.com/video/BV1iW411d7hd/?p=17) | — |
| [12 虚拟内存系统](materials/lectures/12-vm-details.pdf) | 9.7–9.8 | [P18](https://www.bilibili.com/video/BV1iW411d7hd/?p=18) | [W06](../../exercises/course/W06.md) |
| [13 动态分配基础](materials/lectures/13-malloc-basic.pdf) | 9.9 | [P19](https://www.bilibili.com/video/BV1iW411d7hd/?p=19) | L5 |
| [14 动态分配进阶](materials/lectures/14-malloc-advanced.pdf) | 9.9 复习，9.10–9.12 | [P20](https://www.bilibili.com/video/BV1iW411d7hd/?p=20) | 期中复习 |
| [15 程序优化](materials/lectures/15-optimization.pdf) | 5 | [P10](https://www.bilibili.com/video/BV1iW411d7hd/?p=10) | P · [W07](../../exercises/course/W07.md) |
| [16 进程与多任务](materials/lectures/16-processes.pdf) | 8.1–8.4 | [P14](https://www.bilibili.com/video/BV1iW411d7hd/?p=14) | — |
| [17 异常控制流与信号](materials/lectures/17-ecf.pdf) | 8.5–8.8 | [P15](https://www.bilibili.com/video/BV1iW411d7hd/?p=15) | L6 · [W08](../../exercises/course/W08.md) |
| [18 系统 I/O 与文件系统](materials/lectures/18-system-io.pdf) | 10 | [P16](https://www.bilibili.com/video/BV1iW411d7hd/?p=16) | — |
| [19 文件系统与网络编程 Ⅰ](materials/lectures/19-netprog1.pdf) | 11.1–11.4 | [P21](https://www.bilibili.com/video/BV1iW411d7hd/?p=21) | — |
| [20 网络编程 Ⅱ](materials/lectures/20-netprog2.pdf) | 11.4–11.6 | [P22](https://www.bilibili.com/video/BV1iW411d7hd/?p=22) | L7 · [W09](../../exercises/course/W09.md) |
| [21 并发编程](materials/lectures/21-concprog.pdf) | 12.1–12.3 | [P23](https://www.bilibili.com/video/BV1iW411d7hd/?p=23) | — |
| [22 同步基础](materials/lectures/22-sync-basic.pdf) | 12.4、12.5.1–3 | [P24](https://www.bilibili.com/video/BV1iW411d7hd/?p=24) | L8 |
| [23 同步进阶](materials/lectures/23-sync-advanced.pdf) | 12.5.4–5、12.7–8 | [P25](https://www.bilibili.com/video/BV1iW411d7hd/?p=25) | — |
| [24 线程级并行](materials/lectures/24-parallelism.pdf) | 12.6 | [P26](https://www.bilibili.com/video/BV1iW411d7hd/?p=26) | [W10](../../exercises/course/W10.md) |

**录像顺序提醒**　P13 链接在此提前到第 07 讲。P10 优化放到第 15 讲。第 08 讲没有独立的同名录像，直接看新版课件。第 4 章在 06 以后选读。第 19 讲涉及文件系统的部分也以第 18、19 讲的新版 PDF 为准。

## 每讲做一件事

| 讲 | 从这个文件入手 | 学完做一次验证 |
|---|---|---|
| 01 | `intro/hello.c` | 把 hello.c 变成可执行程序。为 .i、.s、.o 各写一句说明，并指出 printf 或 puts 的实现从何而来。 |
| 02 | `data/show-bytes.c` | 先手写 12345 的十六进制和内存字节顺序，再运行示例。浮点题前解释为什么相邻整数可能转成同一个 float。 |
| 03 | `asm/010-mstore.c` | 把 multstore 的三项参数和返回地址标到一次函数调用图上。用 gcc -Og -S 对照。 |
| 04 | `asm/050-exchange.c` | 给 exchange 自写一个调用者。手工预测返回值和指针指向的值，再检查寄存器。做控制流练习。 |
| 05 | `asm/010-main.c` | 分别给 char、int、short 三个字段排两种顺序。用 sizeof 和 offsetof 核对空间差异。做过程调用练习。 |
| 06 | `asm/070-leaq.c` | 写一个有容量参数的字符串复制函数，明确容量为 0、刚好够用、少 1 字节时的约定。 |
| 07 | `link/main.c` | 分开编译 main.c 和 sum.c。用 nm 解释同一符号为什么在两个目标文件中有不同标记。 |
| 08 | `vm/malloc/mm.h` | 给一个动态数组接口写明所有权。画出分配失败、提前返回和正常退出的释放路径。 |
| 09 | `mem/mountain/mountain.c` | 固定数组大小，只改变访问步长。先猜测每条缓存行中有多少数据被用到，再解释趋势。 |
| 10 | `mem/matmult/mm.c` | 假设行大小为 64 字节、int 占 4 字节、首地址对齐。比较按行和按列访问 64×64 数组的空间局部性。 |
| 11 | `vm/mmapcopy.c` | 用 4 KiB 页拆分地址 0x12345。标出页内偏移，并说明地址翻译前后哪些位保持不变。 |
| 12 | `vm/mmapcopy.c` | 画出文件映射前、首次读取后、解除映射后的地址空间。区分缺页、TLB 未命中和磁盘读取。 |
| 13 | `vm/malloc/mm.c` | 画出三次分配后释放中间块的堆布局。标出头部、对齐填充和可用空间。 |
| 14 | `vm/malloc/memlib.c` | 比较立即合并与延迟合并。构造一条能观察到差异的分配序列。 |
| 15 | `opt/combine.c` | 选两个实现，用同一输入先核对结果，再数循环内的调用次数和依赖链长度。 |
| 16 | `ecf/fork.c` | 先画进程树，再列可能的输出顺序。标明哪些约束由程序保证，哪些由调度决定。 |
| 17 | `ecf/sigint.c` | 画出一个子进程退出至父进程回收的时间线，说明通知和回收各解决什么问题。 |
| 18 | `io/cpstdin.c` | 比较两次 open 和一次 open 后 dup。分别画出描述符、打开文件表项和文件偏移。 |
| 19 | `netp/hostinfo.c` | 辨认主机名、IP、网络字节序和端口。解释一个主机名为什么可能返回多个地址。 |
| 20 | `netp/echo.c` | 画一次请求的连接、读写与关闭时序。解释一次 read 为什么未必得到完整的一行。 |
| 21 | `conc/hello.c` | 区分主线程与新线程的栈和共享数据。说明 join 返回时能保证什么。 |
| 22 | `conc/badcnt.c` | 写出两个线程各自对同一计数器加一却丢失一次更新的交错顺序。 |
| 23 | `conc/sbuf.c` | 为两把锁画一张等待图。说明统一加锁顺序能排除哪种循环等待。 |
| 24 | `conc/psum-local.c` | 比较串行与并行求和。令 20% 的工作必须串行，估算 4 个核的理想加速比并分析额外开销。 |

## 实验放在哪里

| 代号 | 相对 labs/ 的目录 | 何时开始 |
|---|---|---|
| L0 | `lab0-cmu-f26` | 01 后做 C 队列和内存管理 |
| L1 | `datalab-csapp3e` | 02 后分整数、浮点两轮 |
| L2 | `bomblab-csapp3e` | 04–06 配合汇编阅读 |
| A | `archlab-csapp3e` | 06 后读第 4 章，选修 Y86-64 |
| X7 | `extras/linkerlab-xjtu` | 07 后看[西交大中文讲义](https://xjtu-ics.github.io/sp-2026/labs/lab6/) |
| L4 | `cachelab-csapp3e` | 10 后做单级缓存与转置 |
| X4 | `extras/cachelab-xjtu-sp26` | L4 后选做[多级缓存 4A](https://xjtu-ics.github.io/sp-2026/labs/lab4A/)，[4B](https://xjtu-ics.github.io/sp-2026/labs/lab4B/) 可复习 |
| L5 | `malloclab-csapp3e` | 13–15 先正确性、后性能 |
| P | `perflab-csapp3e` | 15 后选做，在同一台 EC2 比较性能 |
| L6 | `shlab-csapp3e` | 17 后做 Shell |
| L7 | `proxylab-csapp3e` | 20 后看协议，21–22 后复习并发 |
| L8 | `sfslab-community` | 22–23 结合文件系统和同步，使用社区版本 |

L3 按你之前的安排单独处理。实验目录均保留了各自的说明和本地自测方法。实验环境验收不计入做题进度。

## 学习记录

每讲新建自己的笔记，例如 `notes/personal/01.md`。记录今天最不确定的一句话、用于核实它的一个例子和下次复习要重新推导的一步。不要把个人记录写进校验范围内的原始导航文件。
