"""教材 Proxy Lab 自测。仅支持使用随包 csapp.c 监听的单进程版本。"""
from contextlib import contextmanager
from http.client import HTTPConnection, HTTPException
from pathlib import Path
import errno
import re
import shutil
import socket
import subprocess
import tempfile
import time

HOST = '127.0.0.1'
FILES = ('home.html', 'csapp.c', 'tiny.c', 'godzilla.jpg', 'tiny')


def build(dst):
    # 只在临时副本中让原包的 Open_listenfd 使用 IPv4 回环。
    for sub, target in [('tiny', 'tiny'), ('.', 'proxy')]:
        folder = dst / sub
        folder.mkdir(exist_ok=True)
        for f in Path(sub).iterdir():
            if not f.is_symlink() and f.is_file() and (
                f.name == 'Makefile' or f.suffix in {'.c', '.h', '.html', '.jpg', '.gif'}
            ):
                shutil.copyfile(f, folder / f.name)
        src = folder / 'csapp.c'
        before = b'getaddrinfo(NULL, port, &hints, &listp)'
        data = src.read_bytes()
        if data.count(before) != 1:
            raise SystemExit('csapp.c 版本不同，停止测试')
        src.write_bytes(data.replace(before, b'getaddrinfo("127.0.0.1", port, &hints, &listp)'))
        for source in folder.glob('*.c'):
            if source != src and re.search(rb'\b[Bb]ind\s*\(', source.read_bytes()):
                raise SystemExit('请先核对自定义监听代码。本工具只支持随包的监听函数')
        subprocess.run(['make', '-B', target], cwd=folder, check=True)


@contextmanager
def running(folder, name):
    with socket.socket() as reserve:
        reserve.bind((HOST, 0))
        port = reserve.getsockname()[1]
    with subprocess.Popen(['./'+name, str(port)], cwd=folder, stdout=subprocess.DEVNULL) as child:
        try:
            for _ in range(100):
                if child.poll() is not None:
                    raise SystemExit(f'{name} 已退出，请先完成监听和请求处理')
                # 不发送空连接，以免干扰实验程序。
                with socket.socket() as probe:
                    try:
                        probe.bind((HOST, port))
                    except OSError as exc:
                        if exc.errno != errno.EADDRINUSE:
                            raise
                        break
                time.sleep(0.03)
            else:
                raise SystemExit(f'{name} 未启动')
            yield port
        finally:
            if child.poll() is None:
                child.terminate()
                try:
                    child.wait(2)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait()


def get(proxy, origin, name, expected):
    conn = HTTPConnection(HOST, proxy, timeout=4)
    try:
        conn.request('GET', f'http://{HOST}:{origin}/{name}', headers={'Connection':'close'})
        response = conn.getresponse()
        return response.status == 200 and response.read() == expected
    except (OSError, HTTPException) as exc:
        print(name, exc)
        return False
    finally:
        conn.close()


def concurrent(proxy, origin, expected):
    # 保持第一条请求未完成，等待代理真正连接后再发出第二条。
    with socket.socket() as server:
        server.bind((HOST, 0))
        server.listen(1)
        server.settimeout(4)
        slow = HTTPConnection(HOST, proxy, timeout=4)
        try:
            slow.request('GET', f'http://{HOST}:{server.getsockname()[1]}/wait')
            connection, _ = server.accept()
            with connection:
                return get(proxy, origin, 'home.html', expected)
        except (OSError, HTTPException) as exc:
            print('并发测试', exc)
            return False
        finally:
            slow.close()


def main():
    if not all(Path(f).is_file() for f in ('proxy.c', 'csapp.c', 'tiny/tiny.c', 'tiny/csapp.c')):
        raise SystemExit('请进入教材 Proxy Lab 的 src 目录')
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        tiny = root / 'tiny'
        build(root)
        data = {f: (tiny/f).read_bytes() for f in FILES}
        with running(tiny, 'tiny') as origin, running(root, 'proxy') as proxy:
            basic = sum(get(proxy, origin, f, data[f]) for f in FILES)
        with running(tiny, 'tiny') as origin, running(root, 'proxy') as proxy:
            parallel = concurrent(proxy, origin, data['home.html'])
        with running(root, 'proxy') as proxy:
            with running(tiny, 'tiny') as origin:
                for f in ('tiny.c', 'home.html', 'csapp.c'):
                    get(proxy, origin, f, data[f])
            cached = get(proxy, origin, 'home.html', data['home.html'])
        total = basic*8 + 15*parallel + 15*cached
        print(f'基础 {basic*8}/40  并发 {15*parallel}/15  缓存 {15*cached}/15  本地自测 {total}/70')


if __name__ == '__main__':
    main()
