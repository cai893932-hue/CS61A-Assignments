"""P12(and/or 短路) + P13(cond 命中分支) 自测；未提交，本地验证用"""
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


# ===== P12 and =====
t("(and)", True, "空 and 返回 True")
t("(and #f (print 1))", False, "短路:假值立即返回,print 不执行")
t("(and 1 2 3)", 3, "全真返回最后一个")
t("(and #t #f 5)", False, "中途遇假短路")
t("(and 3 #t)", True, "注意 Scheme 里 3 是真值,返回最后一个 #t")
# ===== P12 or =====
t("(or)", False, "空 or 返回 False")
t("(or 10 (print 1))", 10, "短路:真值立即返回本身,print 不执行")
t("(or #f 2 3 #t #f)", 2, "第一个真值返回本身")
t("(or #f #f)", False, "全假:返回 #f(即最后一个假值)")
t("(or (begin (print 1) #f) (begin (print 2) #f) 6 (begin (print 3) 7))", 6,
  "副作用照常发生,命中 6 后 (print 3) 不执行")
# ===== P13 cond =====
t("(cond (#f (print 2)) (#t 3))", 3, "命中第二个分支,print 不执行")
t("(cond ((= 4 3) 1) ((= 4 4) 2))", 2, "命中第二个分支")
t("(cond ((= 4 4) 1) (else 42))", 1, "先命中就不看 else")
t("(cond ((= 4 3) 1) (else 42))", 42, "else 兜底")
t("(cond ((= 4 4)))", True, "命中且无 body:返回 test 本身")
t("(cond ((= 4 3)))", None, "无 body 分支未命中,继续走,全不中返回 None")
t("(cond ((= 1 1) (define cx 5) cx))", 5, "多表达式 body:eval_all 返回最后值")
t("(define (rank n) (cond ((< n 60) 'a) ((< n 85) 'b) (else 'a)))", None)
t("(rank 90)", "a", "cond+递归函数综合(本地符号统一小写)")
t("(rank 70)", "b")
t("(rank 30)", "a")
print(f"\n{ok}/{total} passed")
