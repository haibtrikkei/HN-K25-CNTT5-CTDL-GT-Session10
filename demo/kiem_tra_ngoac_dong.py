def check(text: str):
    pairs = {"]":"[", "}":"{", ")": "("}
    stack = []

    for ch in text:
        if ch in "({[":
            stack.append(ch)
        elif ch in "]})":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack 

bieu_thuc = "{(2+1)*3} + [{2*5}+7]"

if not check(bieu_thuc):
    print(f"Biểu thức: {bieu_thuc} không đầy đủ cặp đóng mở ngoặc")
else:
    print(f"Biểu thức: {bieu_thuc} đầy đủ cặp đóng mở ngoặc")