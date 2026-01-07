# Bai8
# Su dung lai lop Date tu Bai 7
class Date:
    def __init__(self, d=1, m=1, y=2000):
        self.d = d
        self.m = m
        self.y = y

    def display(self):
        return f"{self.d:02d}/{self.m:02d}/{self.y}"

    def nhap_date(self, label):
        print(f"--- Nhap {label} ---")
        self.d = int(input("  Nhap ngay: "))
        self.m = int(input("  Nhap thang: "))
        self.y = int(input("  Nhap nam: "))

class Employee:
    def __init__(self):
        # Cac thanh phan cua nhan vien
        self.ho_ten = ""
        self.ngay_sinh = Date()      # Kieu Date tu bai tren
        self.ngay_vao_cty = Date()   # Kieu Date tu bai tren

    def nhap_nhan_vien(self):
        self.ho_ten = input("Nhap ho ten nhan vien: ")
        self.ngay_sinh.nhap_date("ngay sinh")
        self.ngay_vao_cty.nhap_date("ngay vao cong ty")

    def in_thong_tin(self):
        print(f"Ho ten: {self.ho_ten}")
        print(f"Ngay sinh: {self.ngay_sinh.display()}")
        print(f"Ngay vao cong ty: {self.ngay_vao_cty.display()}")
        print("-" * 30)

# --- Chuong trinh quan ly nhan vien ---
if __name__ == "__main__":
    danh_sach_nv = []
    so_luong = int(input("Nhap so luong nhan vien can quan ly: "))

    for i in range(so_luong):
        print(f"\n--- Nhap nhan vien thu {i+1} ---")
        nv = Employee()
        nv.nhap_nhan_vien()
        danh_sach_nv.append(nv)

    print("\n" + "="*10 + " DANH SACH NHAN VIEN " + "="*10)
    for nv in danh_sach_nv:
        nv.in_thong_tin()