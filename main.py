import sys
pairs={')':'(',']':'[','}':'{'}
out=[]
for line in sys.stdin.read().splitlines():
    stack=[]; ok=True
    for ch in line:
        if ch in '([{': stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop()!=pairs[ch]: ok=False; break
    out.append('true' if ok and not stack else 'false')
sys.stdout.write('\n'.join(out)+('\n' if out else ''))
