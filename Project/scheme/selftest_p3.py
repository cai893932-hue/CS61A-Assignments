# 教练自测：Scheme Project Problem 3 组合式求值
import sys
sys.path.insert(0, r"C:/Users/86199/CS61A-Assignments/Project/scheme")

from scheme_classes import Frame, SchemeError
from scheme_eval_apply import scheme_eval
from scheme_reader import read_line
from scheme import create_global_frame

passed = failed = 0
def check(name, cond):
    global passed, failed
    if cond: passed += 1
    else:
        failed += 1
        print(f"FAIL: {name}")

g = create_global_frame()

# 基础算术
check("(+ 2 3)", scheme_eval(read_line("(+ 2 3)"), g) == 5)
check("(* (+ 1 2) 4) 嵌套", scheme_eval(read_line("(* (+ 1 2) 4)"), g) == 12)
check("(- 10 3 2) 多参数", scheme_eval(read_line("(- 10 3 2)"), g) == 5)
check("(quotient 7 2)", scheme_eval(read_line("(quotient 7 2)"), g) == 3)

# 符号查环境后参与组合式
g.define("x", 10)
check("(+ x 2) 符号作操作数", scheme_eval(read_line("(+ x 2)"), g) == 12)
check("x 嵌套在深层", scheme_eval(read_line("(* (+ x 2) (- x 5))"), g) == 60)

# 操作符位置也可以是组合式求值结果（内建函数引用）
check("((lambda ...) 形不适用) 内建符号作操作符", scheme_eval(read_line("(+ 1 (* 2 3))"), g) == 7)

# 错误路径：操作符未定义
try:
    scheme_eval(read_line("(foo 1 2)"), g)
    check("未定义操作符应抛 SchemeError", False)
except SchemeError as e:
    check("未定义操作符抛 SchemeError", "unknown identifier" in str(e))
# 错误路径：操作数未定义
try:
    scheme_eval(read_line("(+ 1 y)"), g)
    check("未定义操作数应抛 SchemeError", False)
except SchemeError as e:
    check("未定义操作数抛 SchemeError", "unknown identifier" in str(e))

# 注：quote（本地为 Problem 5）未实现，不在 P3 验证范围

print(f"\n结果: {passed} 过 / {failed} 挂")
sys.exit(1 if failed else 0)
