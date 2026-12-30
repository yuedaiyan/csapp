# CS:APP 第三版教材源码

[官方索引](https://csapp.cs.cmu.edu/3e/code.html) · [原包记录](original/SOURCES.txt) · [文件校验表](CODE.sha256)

从下表选本章入口。在教材中看到 `code/...` 时，直接在本目录查找同一路径。
保留 `code/` 作为对照，改写示例时可以复制到自己项目的 `playground/`。
★ 表示从扩展包补入。第 4 章的两个文件是 x86-64 栈指令示例，Y86-64 模拟器另见 Architecture Lab。

| 章 | 主题 | 先看这些文件 |
|---|---|---|
| 1 | 系统漫游 | [`intro/hello.c`](code/intro/hello.c) |
| 2 | 信息的表示和处理 | [`data/show-bytes.c`](code/data/show-bytes.c) |
| 3 | 程序的机器级表示 | [`asm/010-main.c`](code/asm/010-main.c)★ · [`asm/010-mstore.c`](code/asm/010-mstore.c)★ · [`asm/050-exchange.c`](code/asm/050-exchange.c)★ |
| 4 | 处理器体系结构 | [`arch/pushpoptest.c`](code/arch/pushpoptest.c)★ · [`arch/pp.s`](code/arch/pp.s)★ |
| 5 | 优化程序性能 | [`opt/vec.c`](code/opt/vec.c) · [`opt/combine.c`](code/opt/combine.c)★ |
| 6 | 存储器层次结构 | [`mem/mountain/mountain.c`](code/mem/mountain/mountain.c) · [`mem/matmult/mm.c`](code/mem/matmult/mm.c) |
| 7 | 链接 | [`link/main.c`](code/link/main.c) · [`link/sum.c`](code/link/sum.c) |
| 8 | 异常控制流 | [`ecf/fork.c`](code/ecf/fork.c) · [`ecf/sigint.c`](code/ecf/sigint.c) |
| 9 | 虚拟内存 | [`vm/mmapcopy.c`](code/vm/mmapcopy.c)★ · [`vm/malloc/mm.c`](code/vm/malloc/mm.c) |
| 10 | 系统级 I/O | [`io/cpstdin.c`](code/io/cpstdin.c) · [`io/cpfile.c`](code/io/cpfile.c) |
| 11 | 网络编程 | [`netp/hostinfo.c`](code/netp/hostinfo.c) · [`netp/echo.c`](code/netp/echo.c) |
| 12 | 并发编程 | [`conc/hello.c`](code/conc/hello.c) · [`conc/badcnt.c`](code/conc/badcnt.c) |

## 在 Ubuntu 编译

下面的命令从本 README 所在目录执行。单文件程序可使用已有的 VS Code 构建任务。
多个文件和公共库请在终端明确列出依赖。部分示例只有函数或代码片段，没有 main。

```bash
mkdir -p .csapp-build
gcc -g -Og code/intro/hello.c -o .csapp-build/hello
./.csapp-build/hello

gcc -g -Og code/link/main.c code/link/sum.c -o .csapp-build/sum
./.csapp-build/sum
echo $?  # 预期为 3，程序用返回值给出 1 + 2

gcc -std=gnu11 -g -Og -Icode/include code/io/cpstdin.c code/src/csapp.c -pthread -o .csapp-build/cpstdin
printf 'CSAPP\n' | ./.csapp-build/cpstdin
```

[csapp.h](code/include/csapp.h) 提供函数声明和类型，[csapp.c](code/src/csapp.c) 提供实现。
本目录使用教材版本，保留各实验自己的同名文件。无需安装到系统目录。
第 5 章向量代码需要选择数据类型，例如编译单个对象时使用 `-DLONG`。
教材包和补充包原件保存在 original/。只需查询扩展包目录时执行 `tar tf original/code-all.tar | less`。

## 从扩展包补入的文件

- [asm/010-main.c](code/asm/010-main.c)
- [asm/010-mstore.c](code/asm/010-mstore.c)
- [asm/050-exchange.c](code/asm/050-exchange.c)
- [asm/070-leaq.c](code/asm/070-leaq.c)
- [arch/pushpoptest.c](code/arch/pushpoptest.c)
- [arch/pp.s](code/arch/pp.s)
- [opt/combine.c](code/opt/combine.c)
- [mem/mountain/clock.h](code/mem/mountain/clock.h)
- [mem/mountain/clock.c](code/mem/mountain/clock.c)
- [mem/mountain/fcyc2.h](code/mem/mountain/fcyc2.h)
- [mem/mountain/fcyc2.c](code/mem/mountain/fcyc2.c)
- [mem/matmult/clock.h](code/mem/matmult/clock.h)
- [mem/matmult/clock.c](code/mem/matmult/clock.c)
- [mem/matmult/fcycmm.c](code/mem/matmult/fcycmm.c)
- [link/vector.h](code/link/vector.h)
- [vm/mmapcopy.c](code/vm/mmapcopy.c)
