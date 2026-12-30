# Architecture Lab

对应 CSAPP 第四章：处理器体系结构。

## 编译环境

- Ubuntu 24.04 LTS (x86-64)
- GCC
- Make
- Flex
- Bison
- Perl

## 编译方法

在实验根目录执行：

```bash
cd src/sim
make GUIMODE= TKLIBS= TKINC= LEXLIB= CC="gcc -fcommon"
```

## 兼容性说明

原始实验包在现代 Linux 环境下存在以下兼容性问题。

1. Tcl/Tk 图形界面依赖较旧，因此采用无图形界面的命令行模式。
2. GCC 10 起默认启用 `-fno-common`，导致原始代码出现
   `multiple definition` 链接错误。
3. 通过覆盖编译器变量 `CC`，统一添加 `-fcommon` 参数。

以上调整无需修改原始源码及 Makefile。

## 编译结果

| 程序 | 功能 |
|---|---|
| misc/yas | Y86-64 汇编器 |
| misc/yis | 指令集模拟器 |
| misc/hcl2c | HCL 转 C 工具 |
| seq/ssim | 顺序处理器模拟器 |
| pipe/psim | 流水线处理器模拟器 |