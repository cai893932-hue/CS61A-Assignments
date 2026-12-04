"""P14 make_let_frame 自测 + P1-P13 回归；未提交，本地验证用"""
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
    if r == expected or str(r) == str(expected):
        ok += 1
        print(f"PASS  {expr} -> {r} {note}")
    else:
        print(f"FAIL  {expr} -> {r}  (expect {expected}) {note}")


# ---- P14: let 基础 ----
t("(let ((x 2) (y 3)) (+ x y))", 5, "docstring 例")
t("(let ((x (+ 2 3)) (y (* 2 4))) (+ x y))", 13, "val 是表达式")
t("(let () (+ 1 2))", 3, "空 bindings")
t("(let ((a 1)) (define b 2) (+ a b))", 3, "body 多表达式+副作用")

# ---- P14: 并行绑定语义（理论落地验证）----
t("(define wx 1)", None, "外部绑定 wx=1")
t("(let ((wx 2) (wy wx)) wy)", 1, "y 的 val 在外部帧求值 -> 取外部 wx=1")
t("(let ((x 10)) (let ((x 2) (y x)) y))", 10, "嵌套 let 同理")

# ---- 回归 P3/P4/P5/P6/P7/P8/P9/P10/P11/P12/P13 ----
t("(+ 2 3)", 5, "P3")
t("(define (df x) (+ x 2))", None, "P10")
t("(df 4)", 6)
t("(quote (+ 1 2))", "(+ 1 2)", "P5")
t("(begin (define bg 1) (+ bg 1))", 2, "P6")
t("((lambda (x) (+ x 1)) 2)", 3, "P8/P9 端到端")
t("(define mk (mu () (* wx 100)))", None, "P11 mu")
t("(mk)", 100, "mu 调用处 env -> wx=1")
t("(and 1 2 3)", 3, "P12")
t("(or #f 7)", 7, "P12")
t("(cond ((= 1 2) 'no) ((= 1 1) 'yes) (else 'else))", "yes", "P13")

print(f"\n{ok}/{total} passed")
