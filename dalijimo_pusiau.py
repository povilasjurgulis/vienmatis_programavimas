# Vienmačio optimizavimo intervalo dalijimo pusiau algoritmas

def dal_pusiau_fun(f, l, r):
    e = 0.0001
    xm = (l + r) / 2
    L = r - l
    it = 0
    fxm = f(xm)
    func_count = 1
    save_x = []
    save_x.append(xm)
    while(L >= e):
        x1 = l + L/4
        x2 = r - L/4
        it += 1

        fx1 = f(x1)
        fx2 = f(x2)
        func_count += 2

        if fx1 < fxm:
            r = xm
            xm = x1
            fxm = fx1
        elif fx2 < fxm:
            l = xm
            xm = x2
            fxm = fx2
        else:
            l = x1
            r = x2
        L = r - l
        save_x.append(xm)
        save_x.append(x1)
        save_x.append(x2)
    return xm, it, func_count, save_x

