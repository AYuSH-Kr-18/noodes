import sys
def repfig(s, cap, new):
    i = s.index(r"\figcap{" + cap)
    a = s.rfind(r"\begin{tikzpicture}", 0, i)
    b = s.index(r"\end{tikzpicture}", a) + len(r"\end{tikzpicture}")
    assert b < i
    return s[:a] + new.strip() + s[b:]
