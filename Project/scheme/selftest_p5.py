# 教练自测：Scheme Project Problem 5 do_quote_form（不求值，原样返回参数）
import sys
sys.path.insert(0, r"C:/Users/86199/CS61A-Assignments/Project/scheme")

from scheme import create_global_frame, scheme_eval, read_line
from scheme_classes import Pair, SchemeError

passed = failed = 0
def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print(f"FAIL: {name}")

g = create_global_frame()
def ev(src):
    return scheme_eval(read_line(src), g)

# 数值 quote 直接返回数字本身
check("(quote 1) -> 1", ev("(quote 1)") == 1)

# 符号 quote 返回 Symbol 对象而非查环境
r = ev("(quote a)")
check("(quote a) 返回符号字符串 a", isinstance(r, str) and r == "a")
r = ev("'x")
check("'x 缩写等价于 (quote x)", isinstance(r, str) and r == "x")

# 表达式 quote 返回 Pair 结构本身，不求值成 3
r = ev("(quote (+ 1 2))")
check("(quote (+ 1 2)) 返回 Pair", isinstance(r, Pair) and str(r) == "(+ 1 2)")

# 已有绑定不改变 quote 结果
g.define("y", 99)
r = ev("(quote y)")
check("quote y 不求值成 99", isinstance(r, str) and r == "y")

# 嵌套结构原样保留
r = ev("(quote (1 2 (3 4)))")
check("嵌套 quote 原样", isinstance(r, Pair) and str(r) == "(1 2 (3 4))")

# define 与组合式回归
ev("(define z 5)")
check("define 仍工作", ev("z") == 5)
check("组合式仍工作", ev("(+ z 2)") == 7)

# 错误路径：quote 必须恰好一个参数
for src in ("(quote)", "(quote 1 2)"):
    try:
        ev(src)
        check(f"{src} 应抛 SchemeError", False)
    except SchemeError:
        check(f"{src} 抛 SchemeError", True)

print(f"\n结果: {passed} 过 / {failed} 挂")
sys.exit(1 if failed else 0)
