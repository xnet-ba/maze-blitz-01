import sys, os

def solve_batch(tok):
    p = 0
    T = int(tok[p]); p += 1
    out = []
    for _ in range(T):
        R = int(tok[p]); C = int(tok[p+1]); p += 2
        stride = C + 2
        Npad = (R + 2) * stride
        g = bytearray(b'#' * Npad)
        sr = sc = er = ec = -1
        # copy rows + locate S/E
        for r in range(R):
            row = tok[p]; p += 1
            o = (r + 1) * stride + 1
            g[o:o+C] = row
            j = row.find(83)
            if j != -1:
                sr = r; sc = j
            j = row.find(69)
            if j != -1:
                er = r; ec = j
        # Manhattan-1 shortcut
        dr = sr - er
        if dr < 0: dr = -dr
        dc = sc - ec
        if dc < 0: dc = -dc
        if dr + dc == 1:
            out.append('1')
            continue
        sp = (sr + 1) * stride + sc + 1
        ep = (er + 1) * stride + ec + 1
        d = [0] * Npad
        d[sp] = 1
        d[ep] = -1
        qs = [sp]
        qe = [ep]
        is_ = 0
        ie_ = 0
        gg = g
        ans = -1
        # bidirectional BFS, expand smaller frontier layer by layer
        while is_ < len(qs) and ie_ < len(qe):
            if len(qs) - is_ <= len(qe) - ie_:
                end = len(qs)
                found = False
                while is_ < end:
                    u = qs[is_]; is_ += 1
                    du = d[u]
                    nd = du + 1
                    v = u - 1
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qs.append(v)
                        elif dv < 0:
                            ans = du - dv - 1; found = True; break
                    v = u + 1
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qs.append(v)
                        elif dv < 0:
                            ans = du - dv - 1; found = True; break
                    v = u - stride
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qs.append(v)
                        elif dv < 0:
                            ans = du - dv - 1; found = True; break
                    v = u + stride
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qs.append(v)
                        elif dv < 0:
                            ans = du - dv - 1; found = True; break
                if found:
                    break
            else:
                end = len(qe)
                found = False
                while ie_ < end:
                    u = qe[ie_]; ie_ += 1
                    du = d[u]
                    nd = du - 1
                    v = u - 1
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qe.append(v)
                        elif dv > 0:
                            ans = dv - du - 1; found = True; break
                    v = u + 1
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qe.append(v)
                        elif dv > 0:
                            ans = dv - du - 1; found = True; break
                    v = u - stride
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qe.append(v)
                        elif dv > 0:
                            ans = dv - du - 1; found = True; break
                    v = u + stride
                    if gg[v] != 35:
                        dv = d[v]
                        if dv == 0:
                            d[v] = nd; qe.append(v)
                        elif dv > 0:
                            ans = dv - du - 1; found = True; break
                if found:
                    break
        out.append(str(ans))
    return out

def main():
    inp_dir = '/input'
    try:
        names = os.listdir(inp_dir)
    except OSError:
        names = []
    in_files = [n for n in names if n.endswith('.in')] if names else []
    if in_files:
        fn = in_files[0]
        with open(os.path.join(inp_dir, fn), 'rb') as f:
            data = f.read().split()
        out = solve_batch(data)
        base = fn[:-3] if fn.endswith('.in') else fn
        os.makedirs('/output', exist_ok=True)
        with open(os.path.join('/output', base + '.out'), 'w') as f:
            f.write('\n'.join(out) + '\n')
    else:
        data = sys.stdin.buffer.read().split()
        if not data:
            return
        out = solve_batch(data)
        sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
