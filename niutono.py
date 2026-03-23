# Niutono metodo algoritmas

import sympy as sp # naudoti pip install sympy (daryti per terminalą, kad atsisiųsti išvestinių skaičiavimą)

def niutono_metodo_fun(f, x0):
    x = sp.Symbol('x')
    f = f(x)
    f_derivative = sp.diff(f, x)
    f_2nd_derivative = sp.diff(f_derivative, x)
    e = 1e-4 # epsilon
    e2 = 1e-12
    max_i = 50
    x1 = float(x0)
    save_x = []
    save_x.append(x1)

    for i in range(1, max_i+1):

        isvest = float(sp.N(f_derivative.subs(x, x1))) # f'(x1)
        isvest2 = float(sp.N(f_2nd_derivative.subs(x, x1))) # f''(x1)
        if(abs(isvest2) < e2):
            raise ValueError("f''(x) per maža, Niutono žingsnis nestabilus")
        
        x_new = float(x1 - isvest / isvest2)
        save_x.append(x_new)
        if abs(x_new - x1) <= e:
            return x_new, i, save_x

        x1 = x_new

    return x1, max_i, save_x
        