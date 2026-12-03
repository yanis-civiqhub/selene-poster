"""Mini-constructeur MathML (MathML Core, rendu par Chrome, Firefox et Safari) pour les formules du poster."""
import re

FN = {"min", "max", "med", "log", "argmin", "sign", "frac"}


def mi(x, v=None):
    return f'<mi mathvariant="{v}">{x}</mi>' if v else f"<mi>{x}</mi>"


def mn(x):
    return f"<mn>{x}</mn>"


def mo(x, stretchy=False):
    return f'<mo stretchy="false">{x}</mo>' if not stretchy else f"<mo>{x}</mo>"


def mt(x):
    return f"<mtext>{x}</mtext>"


def row(*a):
    return "<mrow>" + "".join(a) + "</mrow>"


def sub(b, s):
    return f"<msub>{row(b)}{row(s)}</msub>"


def sup(b, s):
    return f"<msup>{row(b)}{row(s)}</msup>"


def subsup(b, s, p):
    return f"<msubsup>{row(b)}{row(s)}{row(p)}</msubsup>"


def frac(a, b):
    return f"<mfrac>{row(a)}{row(b)}</mfrac>"


def under(b, u):
    return f"<munder>{row(b)}{row(u)}</munder>"


def uo(b, u, o):
    return f"<munderover>{row(b)}{row(u)}{row(o)}</munderover>"


def sp(w=".3em"):
    return f'<mspace width="{w}"/>'


def e(s):
    """Jetons séparés par des espaces : nombre -> mn, mot de fonction -> mi droit, lettre -> mi, sinon mo.
    Préfixes : '~' = texte (mtext), '#' = mi droit, '_' = indice sur le jeton précédent (a_b)."""
    out = []
    for tok in s.split():
        if tok.startswith("~"):
            out.append(mt(tok[1:].replace("_", " ")))
        elif tok.startswith("#"):
            out.append(mi(tok[1:], "normal"))
        elif "_" in tok and len(tok) > 1 and not tok.startswith("_"):
            b, s_ = tok.split("_", 1)
            out.append(sub(e1(b), e1(s_)))
        elif "^" in tok and len(tok) > 1:
            b, s_ = tok.split("^", 1)
            out.append(sup(e1(b), e1(s_)))
        else:
            out.append(e1(tok))
    return "".join(out)


def e1(tok):
    if re.fullmatch(r"[0-9]+([,.][0-9]+)?", tok):
        return mn(tok)
    if tok in FN:
        return mi(tok, "normal") if len(tok) == 1 else mi(tok)
    if re.fullmatch(r"[A-Za-zα-ωΑ-Ω𝔼ℓΦΔΠ𝒰]", tok):
        return mi(tok)
    if re.fullmatch(r"[A-Za-z]{2,}", tok):
        return mi(tok, "normal")
    return mo(tok)


def M(*parts, block=False):
    d = ' display="block"' if block else ""
    return f"<math{d}>" + row(*parts) + "</math>"


def frK(num="2"):
    return frac(mn(num), row(e("K − 1")))


SUM = '<mo largeop="true" movablelimits="false">∑</mo>'


def Sum(lo, hi=None):
    return uo(SUM, e(lo), e(hi)) if hi else under(SUM, e(lo))


def Min(lo):
    return under('<mo movablelimits="false">min</mo>', e(lo))
