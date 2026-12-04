"""P10(define 函数简写) + P11(mu 动态作用域) 自测；未提交，本地验证用"""
import sys
sys.path.insert(0, r"C:\Users\86199\CS61A-Assignments\Project\scheme")

from scheme import create_global_frame, scheme_eval, read_line, SchemeError

env = create_global_frame()
ok = total = 0


def t(expr, expected, note=""):
    global ok, total
    total += 1
    try:
        r = scheme_eval(read_line(expr), env)
    except SchemeError as e:
        r = f"SchemeError: {e}"
    if r == expected:
        ok += 1
        print(f"PASS  {expr} -> {r} {note}")
    else:
        print(f"FAIL  {expr} -> {r}  期望 {expected}  {note}")


# ===== P10 define 函数简写 =====
t("(define (sq x) (* x x))", None)
t("(sq 6)", 36)
t("(define (add2 x y) (+ x y))", None)
t("(add2 3 4)", 7)
# 多表达式 body：写成 expressions.rest.rest 会丢掉 (define y 2)，y 未绑定即崩
t("(define (g x) (define y 2) (+ x y))", None)
t("(g 5)", 7)
# 递归
t("(define (fact n) (if (<= n 1) 1 (* n (fact (- n 1)))))", None)
t("(fact 5)", 120)
# 简写定义的是 LambdaProcedure（词法作用域）：内部 define z=42 不影响外层
t("(define z 9)", None)
t("(define (getz) z)", None)
t("(define (shell) (define z 42) (getz))", None)
t("(shell)", 9, "define 简写=词法作用域,查定义处 z=9")

# ===== P11 mu =====
t("(define a 100)", None)
t("(define b 200)", None)
t("(define f (mu () (* a b)))", None)
t("(f)", 20000, "mu 在全局调用,用全局 a/b")
t("(define g (mu () (begin (define a 3) (define b 4) (f))))", None)
t("(g)", 12, "动态作用域:f 用调用处 g 子帧的 a=3,b=4")
t("(f)", 20000, "回到全局再调,仍用全局")
# 词法对照:lambda 版本在同样场景下结果不同
t("(define lf (lambda () (* a b)))", None)
t("(define lg (mu () (begin (define a 3) (define b 4) (lf))))", None)
t("(lg)", 20000, "对照:lambda 捕获定义处(全局),a=100,b=200")
# mu 带形参:形参绑定在调用处 env 建的子帧
t("(define y 7)", None)
t("(define h (mu (x) (+ x y)))", None)
t("(h 5)", 12, "x=形参,y 来自调用处全局=7")
t("(define h2 (mu (x) (define y 10) (+ x y)))", None)
t("(h2 5)", 15, "调用处子帧局部 y=10 遮蔽全局")

print(f"\n{ok}/{total} passed")
