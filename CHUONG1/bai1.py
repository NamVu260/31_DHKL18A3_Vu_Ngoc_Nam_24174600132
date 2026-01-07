# Bai1
class HinhChuNhat:
    def __init__(self):
        self.canh1 = 0
        self.canh2 = 0

    def nhap_du_lieu(self):
        self.canh1 = float(input("Nhap do dai canh thu nhat: "))
        self.canh2 = float(input("Nhap do dai canh thu hai: "))

    def tinh_chu_vi(self):
        return (self.canh1 + self.canh2) * 2

    def tinh_dien_tich(self):
        return self.canh1 * self.canh2

    def in_thong_tin(self):
        print("\n--- Thong tin hinh chu nhat ---")
        print(f"Canh 1: {self.canh1}")
        print(f"Canh 2: {self.canh2}")
        print(f"Chu vi: {self.tinh_chu_vi()}")
        print(f"Dien tich: {self.tinh_dien_tich()}")

# Chuong trinh chinh
if __name__ == "__main__":
    hcn = HinhChuNhat()
    hcn.nhap_du_lieu()
    hcn.in_thong_tin()