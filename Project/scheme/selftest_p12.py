# 教练自测：Scheme Project Problem 1-2 等价验证
import sys
sys.path.insert(0, r"C:/Users/86199/CS61A-Assignments/Project/scheme")

from pair import Pair, nil
from scheme_classes import Frame, SchemeError, BuiltinProcedure
from scheme_eval_apply import scheme_eval, scheme_apply
from scheme_reader import read_line

passed = failed = 0
def check(name, cond):
    global passed, failed
    if cond: passed += 1
    else:
        failed += 1
        print(f"FAIL: {name}")

# --- Problem 1: Frame.define / Frame.lookup ---
f = Frame(None)
f.define("x", 3)
check("define+lookup 本帧", f.lookup("x") == 3)
f.define("x", 5)
check("define 覆盖", f.lookup("x") == 5)
try:
    f.lookup("nope")
    check("未知符号应抛 SchemeError", False)
except SchemeError as e:
    check("未知符号抛 SchemeError", "nope" in str(e))

# 父帧查找：手动造子帧（make_child_frame 属 P8，未测）
child = Frame(None)
child.parent = f
check("子帧沿父帧查找", child.lookup("x") == 5)

# --- Problem 2: BuiltinProcedure 应用 ---
add2 = BuiltinProcedure(lambda a, b: a + b, name="add2")
check("两参数调用", scheme_apply(add2, Pair(2, Pair(3, nil)), f) == 5)
zero = BuiltinProcedure(lambda: 42, name="zero")
check("零参数调用", scheme_apply(zero, nil, f) == 42)
bad = BuiltinProcedure(lambda a: a, name="bad")
try:
    scheme_apply(bad, Pair(1, Pair(2, nil)), f)
    check("参数个数错应抛 SchemeError", False)
except SchemeError as e:
    check("参数个数错抛 SchemeError", "incorrect" in str(e))
# need_env=True 时应把 env 追加到参数末尾
env_probe = BuiltinProcedure(lambda got: got, need_env=True, name="probe")
check("need_env 追加 env", scheme_apply(env_probe, nil, f) is f)
check("need_env 带原参数", scheme_apply(
    BuiltinProcedure(lambda a, e: (a, e), need_env=True), Pair(7, nil), f) == (7, f))

# --- 端到端：走完整 eval ---
g = Frame(None)
check("eval 数字", scheme_eval(read_line("6"), g) == 6)
# 注：组合式 (+ 2 3) 需 Problem 3（未做），不在 P1-2 验证范围
try:
    scheme_eval(read_line("y"), g)
    check("eval 未知符号应抛 SchemeError", False)
except SchemeError as e:
    check("eval 未知符号抛错", "unknown identifier" in str(e))

print(f"\n结果: {passed} 过 / {failed} 挂")
sys.exit(1 if failed else 0)
