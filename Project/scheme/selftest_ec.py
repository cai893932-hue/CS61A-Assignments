"""EC 尾递归 trampoline 自测 + P1-P14 回归；未提交，本地验证用"""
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


# ---- 基础回归 ----
t("(+ 2 3)", 5)
t("(cons 1 2)", "(1 . 2)")
t("(let ((x 2) (y 3)) (+ x y))", 5)
t("((lambda (x) (+ x 1)) 2)", 3)

# ---- EC 尾递归：小循环 ----
t("(define (loop n) (if (= n 0) 'done (loop (- n 1))))", None, "define")
t("(loop 10)", "done", "10 次")

# ---- EC 尾递归：100000 次不爆栈 ----
total += 1
try:
    r = scheme_eval(read_line("(loop 100000)"), env)
    if r == "done":
        ok += 1
        print("PASS  (loop 100000) -> done  100000 次尾递归不爆栈")
    else:
        print(f"FAIL  (loop 100000) -> {r} (expect done)")
except RecursionError as e:
    print(f"FAIL  (loop 100000) RecursionError: {e}")
except Exception as e:
    print(f"FAIL  (loop 100000) {type(e).__name__}: {e}")

print(f"\n== {ok}/{total} passed ==")
