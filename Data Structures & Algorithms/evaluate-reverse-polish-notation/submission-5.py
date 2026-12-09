class Solution:
    def calcRPN(self, l, r, op):
        if op == "*":
            return l * r
        elif op == "/":
            return int(float(l) / r) # truncates towards zero , ie lower bound
        elif op == "-":
            return l - r
        else:
            return l + r

    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        operands = set(["+", "-", "*", "/"])
        for el in tokens:
            if el not in operands:
                st.append(int(el))
            else:
                r = st.pop()
                l = st.pop()
                st.append(self.calcRPN(l, r, el))
        return st[0]