import os

_BLOCK = bytes(1 if i in (35, 10) else 0 for i in range(256))
_BITS = bytes(48 if i in (35, 10) else 49 for i in range(256))


def _bidir(m, st, s, e):
    vis = bytearray(m.translate(_BLOCK))
    vis += b"\x01" * (st + 1)
    vis[s] = 2
    vis[e] = 3
    fa = [s]
    fb = [e]
    da = db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nxt = []
            ap = nxt.append
            for p in fa:
                n = p - 1
                v = vis[n]
                if v == 3:
                    return da + db
                if v == 0:
                    vis[n] = 2
                    ap(n)
                n = p + 1
                v = vis[n]
                if v == 3:
                    return da + db
                if v == 0:
                    vis[n] = 2
                    ap(n)
                n = p - st
                v = vis[n]
                if v == 3:
                    return da + db
                if v == 0:
                    vis[n] = 2
                    ap(n)
                n = p + st
                v = vis[n]
                if v == 3:
                    return da + db
                if v == 0:
                    vis[n] = 2
                    ap(n)
            fa = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for p in fb:
                n = p - 1
                v = vis[n]
                if v == 2:
                    return da + db
                if v == 0:
                    vis[n] = 3
                    ap(n)
                n = p + 1
                v = vis[n]
                if v == 2:
                    return da + db
                if v == 0:
                    vis[n] = 3
                    ap(n)
                n = p - st
                v = vis[n]
                if v == 2:
                    return da + db
                if v == 0:
                    vis[n] = 3
                    ap(n)
                n = p + st
                v = vis[n]
                if v == 2:
                    return da + db
                if v == 0:
                    vis[n] = 3
                    ap(n)
            fb = nxt
    return -1


def _astar(m, st, s, e):
    blocked = m.translate(_BLOCK) + b"\x01" * (st + 1)
    er, ec = divmod(e, st)
    sr, sc = divmod(s, st)
    g = [-1] * (len(m) + st + 1)
    g[s] = 0
    f = abs(sr - er) + abs(sc - ec)
    buckets = {f: [s]}
    get = buckets.get
    while buckets:
        b = get(f)
        if not b:
            f += 2
            continue
        p = b.pop()
        if not b:
            del buckets[f]
        r, c = divmod(p, st)
        h = abs(r - er) + abs(c - ec)
        gp = f - h
        if gp != g[p]:
            continue
        if p == e:
            return gp
        ng = gp + 1
        n = p + 1
        if not blocked[n] and (g[n] < 0 or ng < g[n]):
            g[n] = ng
            nf = ng + (h - 1 if c < ec else h + 1)
            bb = get(nf)
            if bb is None:
                buckets[nf] = [n]
            else:
                bb.append(n)
        n = p - 1
        if not blocked[n] and (g[n] < 0 or ng < g[n]):
            g[n] = ng
            nf = ng + (h - 1 if c > ec else h + 1)
            bb = get(nf)
            if bb is None:
                buckets[nf] = [n]
            else:
                bb.append(n)
        n = p + st
        if not blocked[n] and (g[n] < 0 or ng < g[n]):
            g[n] = ng
            nf = ng + (h - 1 if r < er else h + 1)
            bb = get(nf)
            if bb is None:
                buckets[nf] = [n]
            else:
                bb.append(n)
        n = p - st
        if not blocked[n] and (g[n] < 0 or ng < g[n]):
            g[n] = ng
            nf = ng + (h - 1 if r > er else h + 1)
            bb = get(nf)
            if bb is None:
                buckets[nf] = [n]
            else:
                bb.append(n)
    return -1


def _bitpar(m, st, s, e, probe):
    n = len(m)
    open_bits = int(m.translate(_BITS), 2)
    start = 1 << (n - 1 - s)
    goal = 1 << (n - 1 - e)
    remaining = open_bits ^ start
    frontier = start
    d = 0
    sparse = max(10, n // 1500)
    while frontier:
        d += 1
        frontier = (
            (frontier << 1)
            | (frontier >> 1)
            | (frontier << st)
            | (frontier >> st)
        ) & remaining
        if frontier & goal:
            return d
        remaining ^= frontier
        if d == probe and frontier.bit_count() < sparse:
            return None
    return -1


def _solve(m):
    c = m.find(b"\n")
    if c < 0:
        m = m + b"\n"
        st = len(m)
    else:
        st = c + 1
    s = m.find(b"S")
    e = m.find(b"E")
    n = len(m)
    if n < 5000:
        return _bitpar(m, st, s, e, 0)
    rows = n // st
    density = 1.0 - m.count(35) / (n - rows)
    if density > 0.86:
        return _astar(m, st, s, e)
    ans = _bitpar(m, st, s, e, 28)
    if ans is None:
        if density > 0.75:
            return _astar(m, st, s, e)
        return _bidir(m, st, s, e)
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [x for x in os.listdir(in_dir) if x.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    mazes = data.rstrip(b"\n").split(b"\n\n") if data.strip() else []
    text = "\n".join(str(_solve(m)) for m in mazes)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(text + "\n" if text else "")


if __name__ == "__main__":
    main()
