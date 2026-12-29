#!/bin/bash
# 由 VS Code 传入当前源文件的绝对路径。只编译独立的单文件程序。
set -eu
src=${1:?请先打开并保存一个 C 或 C++ 源文件}
case "$src" in
    *.c)                  compiler=/usr/bin/gcc; standard=c11 ;;
    *.cpp|*.cc|*.cxx|*.C) compiler=/usr/bin/g++; standard=c++17 ;;
    *) echo "请选择 .c、.cpp、.cc、.cxx 或 .C 源文件后再构建。" >&2; exit 2 ;;
esac

out_dir="$(dirname "$src")/.csapp-build"
out="$out_dir/$(basename "$src").out"
mkdir -p "$out_dir"
printf '使用 %s (%s) 编译 %s\n' "$compiler" "$standard" "$src"
"$compiler" "-std=$standard" -Wall -Wextra -g -O0 "$src" -o "$out"
printf '已生成 %s\n' "$out"
