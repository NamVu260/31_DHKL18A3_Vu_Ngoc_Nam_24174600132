# Bai9
import math

# Lop cha cao nhat
class DaGiac:
    def __init__(self, so_canh):
        self.so_canh = so_canh

# Hinh binh hanh ke thua tu Da giac
class HinhBinhHanh(DaGiac):
    def __init__(self):
        super().__init__(4) # Mac dinh co 4 canh
        self.canh_day = 0
        self.canh_ben = 0
        self.chieu_cao = 0

    def nhap(self):
        print("--- Nhap thong tin Hinh Binh Hanh ---")
        self.canh_day = float(input("Nhap canh day: "))
        self.canh_ben = float(input("Nhap canh ben: "))
        self.chieu_cao = float(input("Nhap chieu cao: "))

    def tinh_chu_vi(self):
        return (self.canh_day + self.canh_ben) * 2

    def tinh_dien_tich(self):
        return self.canh_day * self.chieu_cao

# Hinh chu nhat ke thua tu Hinh binh hanh
class HinhChuNhat(HinhBinhHanh):
    def nhap(self):
        print("--- Nhap thong tin Hinh Chu Nhat ---")
        self.canh_day = float(input("Nhap chieu dai: "))
        self.chieu_cao = float(input("Nhap chieu rong: "))
        # Trong HCN, canh_ben chinh la chieu_cao
        self.canh_ben = self.chieu_cao 

    def tinh_chu_vi(self):
        return (self.canh_day + self.chieu_cao) * 2

    def tinh_dien_tich(self):
        return self.canh_day * self.chieu_cao

# Hinh vuong ke thua tu Hinh chu nhat
class HinhVuong(HinhChuNhat):
    def nhap(self):
        print("--- Nhap thong tin Hinh Vuong ---")
        canh = float(input("Nhap do dai canh: "))
        self.canh_day = self.chieu_cao = self.canh_ben = canh

# --- Chuong trinh chinh de kiem tra ---
if __name__ == "__main__":
    # Test Hinh Chu Nhat
    hcn = HinhChuNhat()
    hcn.nhap()
    print(f"Chu vi HCN: {hcn.tinh_chu_vi()}")
    print(f"Dien tich HCN: {hcn.tinh_dien_tich()}")

    print("-" * 20)

    # Test Hinh Vuong
    hv = HinhVuong()
    hv.nhap()
    print(f"Chu vi Hinh Vuong: {hv.tinh_chu_vi()}")
    print(f"Dien tich Hinh Vuong: {hv.tinh_dien_tich()}")