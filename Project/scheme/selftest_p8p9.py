# 教练自测：Scheme Project Problem 8 make_child_frame + Problem 9 LambdaProcedure 应用
import sys
sys.path.insert(0, r"C:/Users/86199/CS61A-Assignments/Project/scheme")

# 统一从 scheme 入口导入，避免循环导入导致 scheme_eval NameError
from scheme import (create_global_frame, scheme_eval, read_line,
                    eval_all, Frame, LambdaProcedure, SchemeError)

passed = failed = 0
def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print(f"FAIL: {name}")

# ---------- P8 make_child_frame ----------
g = create_global_frame()
child = g.make_child_frame(read_line("(a b c)"), read_line("(1 2 3)"))
check("P8 绑定 a=1,b=2,c=3", child.bindings == {"a": 1, "b": 2, "c": 3})
check("P8 父帧是 self", child.parent is g)
check("P8 子帧可查全局", child.lookup("+") is g.lookup("+"))
check("P8 零形参", g.make_child_frame(read_line("()"), read_line("()")).bindings == {})
try:
    g.make_child_frame(read_line("(a b)"), read_line("(1)"))
    check("P8 实参数量不符应报错", False)
except SchemeError:
    check("P8 实参数量不符报错", True)

# ---------- P9 LambdaProcedure 应用 ----------
def ev(src, env=None):
    return scheme_eval(read_line(src), env if env is not None else create_global_frame())

check("P9 单参数 ((lambda (x) (+ x 1)) 5) -> 6", ev("((lambda (x) (+ x 1)) 5)") == 6)
check("P9 双参数 ((lambda (x y) (+ x y)) 3 4) -> 7", ev("((lambda (x y) (+ x y)) 3 4)") == 7)
check("P9 多表达式 body 取最后值", ev("((lambda (x) (define y 2) (+ x y)) 3)") == 5)

# 词法作用域：lambda 捕获定义处的全局帧，x 后来被重新绑定为 2
g2 = create_global_frame()
def ev2(src):
    return scheme_eval(read_line(src), g2)
ev2("(define x 1)")
ev2("(define f (lambda () x))")
ev2("(define x 2)")
check("P9 词法作用域 (f) -> 2", ev2("(f)") == 2)

# 闭包捕获局部定义环境：make-adder 返回的函数记住定义时的帧
g3 = create_global_frame()
def ev3(src):
    return scheme_eval(read_line(src), g3)
ev3("(define make-adder (lambda (n) (lambda (x) (+ x n))))")
ev3("(define add3 (make-adder 3))")
check("P9 闭包捕获局部帧 ((add3 4)) -> 7", ev3("(add3 4)") == 7)

try:
    ev("((lambda (x) x) 1 2)")
    check("P9 实参数量不符应报错", False)
except SchemeError:
    check("P9 实参数量不符报错", True)

# ---------- 回归 P1-7 ----------
g4 = create_global_frame()
def ev4(src):
    return scheme_eval(read_line(src), g4)
check("回归 P3 组合式 (+ 2 3) -> 5", ev4("(+ 2 3)") == 5)
check("回归 P5 quote (quote a) -> 'a'", ev4("(quote a)") == "a")
check("回归 P6 begin -> 2", ev4("(begin 1 2)") == 2)
ev4("(define z 9)")
check("回归 P4 define z=9", ev4("z") == 9)

print(f"\n结果: {passed} 过 / {failed} 挂")
sys.exit(1 if failed else 0)
