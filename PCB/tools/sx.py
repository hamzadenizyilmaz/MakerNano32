"""Kucuk S-ifadesi okuyucu/yazici (KiCad dosyalari icin)."""
import re
class Q(str):
    """tirnakli dize"""
def parse(t):
    st=[[]]
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|([()])|([^\s()"]+)',t):
        if m.group(2)=='(': st.append([])
        elif m.group(2)==')': x=st.pop(); st[-1].append(x)
        elif m.group(3) is not None: st[-1].append(m.group(3))
        else: st[-1].append(Q(re.sub(r'\\(.)',lambda k:{'n':'\n'}.get(k[1],k[1]),m.group(1))))
    return st[0][0]
def dump(x,d=0):
    if isinstance(x,Q): return '"'+x.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
    if not isinstance(x,list): return str(x)
    if all(not isinstance(i,list) for i in x): return '('+' '.join(dump(i) for i in x)+')'
    s='('; first=True
    for i in x:
        if isinstance(i,list): s+='\n'+'\t'*(d+1)+dump(i,d+1)
        else: s+=('' if first else ' ')+dump(i)
        first=False
    return s+'\n'+'\t'*d+')'
def find(x,k): return [i for i in x if isinstance(i,list) and i and i[0]==k]
def one(x,k):
    r=find(x,k); return r[0] if r else None
