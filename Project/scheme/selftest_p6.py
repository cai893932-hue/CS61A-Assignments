# 教练自测：Scheme Project Problem 6 eval_all / begin 顺序求值
import sys
sys.path.insert(0, r"C:/Users/86199/CS61A-Assignments/Project/scheme")

from scheme import create_global_frame, scheme_eval, read_line
from scheme_classes import SchemeError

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

# eval_all 基础：单个 / 多个表达式，返回最后一个
check("(1) -> 1", ev("(begin 1)") == 1)
check("(1 2) -> 2", ev("(begin 1 2)") == 2)

# 副作用真的发生，但返回值只取最后一个
ev("(define counter 0)")
ev("(begin (define counter 1) (define counter 2))")
check("begin 内副作用生效（counter=2）", ev("counter") == 2)

# print 副作用发生
import io
from contextlib import redirect_stdout
buf = io.StringIO()
with redirect_stdout(buf):
    x = ev("(begin (print 1) 2)")
check("print 副作用发生了", buf.getvalue().strip() == "1")
check("但返回最后一个 2", x == 2)

# begin 里的 define 可被后续表达式看到
check("(begin (define z 9) z) -> 9", ev("(begin (define z 9) z)") == 9)

# 错误路径：begin 至少要有一个表达式（validate_form 1）
try:
    ev("(begin)")
    check("(begin) 应抛 SchemeError", False)
except SchemeError:
    check("(begin) 抛 SchemeError", True)

# 回归：define / quote / 组合式
check("define 回归", ev("(+ z 1)") == 10)
check("quote 回归", ev("(quote a)") == "a")

print(f"\n结果: {passed} 过 / {failed} 挂")
sys.exit(1 if failed else 0)
