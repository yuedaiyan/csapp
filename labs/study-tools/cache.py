"""从教材 Cache Lab 的 src 运行。调用原包的两个测试程序，保留 53 分制。"""
import re
import subprocess


def result(command, pattern):
    run = subprocess.run(command, stdout=subprocess.PIPE, text=True, errors='replace')
    print(run.stdout, end='')
    rows = re.findall(pattern, run.stdout, re.MULTILINE)
    if run.returncode or len(rows) != 1:
        raise SystemExit(f'{command[0]} 未正常完成，检查编译、Valgrind 和测试输出')
    return rows[0]


def score(ok, misses, low, high, points):
    if not ok or misses >= high:
        return 0
    if misses <= low:
        return points
    return round((1 - (misses - low) / (high - low)) * points, 1)


def main():
    sim = int(result(['./test-csim'], r'^TEST_CSIM_RESULTS=(\d+)$'))
    if not 0 <= sim <= 27:
        raise SystemExit('需要教材版 test-csim')
    total = sim
    summary = [f'模拟器  {sim}/27']
    for m, n, low, high, points in [(32,32,300,600,8), (64,64,1300,2000,8), (61,67,2000,3000,10)]:
        row = result(['./test-trans', '-M', str(m), '-N', str(n)],
                     r'^TEST_TRANS_RESULTS=([01]):(\d+)$')
        ok, misses = map(int, row)
        if ok and not misses:
            raise SystemExit('有效转置的 miss 为零，请先核对 tracegen、地址过滤与 Valgrind 轨迹')
        value = score(ok, misses, low, high, points)
        summary.append(f'{m}×{n}  {value:.1f}/{points}  ' + (f'misses={misses}' if ok else '未通过'))
        total += value
    print(*summary, f'总分  {total:.1f}/53', sep='\n')


if __name__ == '__main__':
    main()
