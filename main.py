import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    pairs = {41: 40, 93: 91, 125: 123}
    out = []
    for line in lines:
        stack = []
        ok = True
        for ch in line:
            if ch in (40, 91, 123):
                stack.append(ch)
            elif ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    ok = False
                    break
        out.append(b"true" if ok and not stack else b"false")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(b"\n".join(out) + (b"\n" if out else b""))

main()
