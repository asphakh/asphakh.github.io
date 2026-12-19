class Acc:
    def __init__(s): s.__bal = 100
    def get(s): return s.__bal
print(Acc().get())