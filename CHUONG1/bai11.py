# Bai11
import math
class TamGiac:
    def __init__(self, a=0, b=0, c=0):
        self.a = a
        self.b = b
        self.c = c

    def nhap(self):
        print("--- Nhap thong tin Tam Giac ---")
        self.a = float(input("Nhap canh a: "))
        self.b = float(input("Nhap canh b: "))
        self.c = float(input("Nhap canh c: "))

    def tinh_chu_vi(self):
        return self.a + self.b + self.c

class TamGiacCan(TamGiac):
    def nhap(self):
        print("--- Nhap thong tin Tam Giac Can ---")
        canh_ben = float(input("Nhap do dai hai canh ben: "))
        canh_day = float(input("Nhap do dai canh day: "))
        self.a = self.b = canh_ben
        self.c = canh_day

class TamGiacDeu(TamGiacCan):
    def nhap(self):
        print("--- Nhap thong tin Tam Giac Deu ---")
        canh = float(input("Nhap do dai canh: "))
        self.a = self.b = self.c = canh

class TamGiacVuong(TamGiac):
    def nhap(self):
        print("--- Nhap thong tin Tam Giac Vuong ---")
        self.a = float(input("Nhap canh goc vuong 1: "))
        self.b = float(input("Nhap canh goc vuong 2: "))
        # Tinh canh huyen theo Pitago
        self.c = math.sqrt(self.a**2 + self.b**2)
        print(f"Canh huyen tu tinh duoc: {self.c:.2f}")

# --- Chay thu Bai 11 ---
if __name__ == "__main__":
    tgd = TamGiacDeu()
    tgd.nhap()
    print(f"Chu vi tam giac deu: {tgd.tinh_chu_vi()}")

    tgv = TamGiacVuong()
    tgv.nhap()
    print(f"Chu vi tam giac vuong: {tgv.tinh_chu_vi()}")