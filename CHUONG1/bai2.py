# Bai2
class TS:
    def __init__(self):
        # Cac thuoc tinh: Ho ten, Toan, Ly, Hoa
        self.ho_ten = ""
        self.toan = 0.0
        self.ly = 0.0
        self.hoa = 0.0

    # Phuong thuc: Nhap thong tin thi sinh
    def nhap_thong_tin(self):
        self.ho_ten = input("Nhap ho ten thi sinh: ")
        self.toan = float(input("Nhap diem Toan: "))
        self.ly = float(input("Nhap diem Ly: "))
        self.hoa = float(input("Nhap diem Hoa: "))

    # Phuong thuc: Tinh tong diem
    def tinh_tong_diem(self):
        return self.toan + self.ly + self.hoa

    # Phuong thuc: In thong tin thi sinh
    def in_thong_tin(self):
        tong = self.tinh_tong_diem()
        print(f"{self.ho_ten:20} | Toan: {self.toan:<5} | Ly: {self.ly:<5} | Hoa: {self.hoa:<5} | Tong: {tong}")

# --- Chuong trinh chinh ---
if __name__ == "__main__":
    danh_sach_ts = []
    n = int(input("Nhap so luong thi sinh: "))

    # 1. Nhap danh sach thi sinh
    for i in range(n):
        print(f"\nNhap thong tin thi sinh thu {i+1}:")
        ts = TS()
        ts.nhap_thong_tin()
        danh_sach_ts.append(ts)

    # 2. Loc danh sach trung tuyen (Tong diem >= 20)
    # Su dung gia thiet diem chuan la 20
    danh_sach_trung_tuyen = [ts for ts in danh_sach_ts if ts.tinh_tong_diem() >= 20]

    # 3. Sap xep danh sach trung tuyen theo thu tu diem tu cao xuong thap
    danh_sach_trung_tuyen.sort(key=lambda x: x.tinh_tong_diem(), reverse=True)

    # 4. In ket qua
    print("\n" + "="*70)
    print("DANH SACH THI SINH TRUNG TUYEN (DIEM >= 20)")
    print("="*70)
    if not danh_sach_trung_tuyen:
        print("Khong co thi sinh nao trung tuyen.")
    else:
        for ts in danh_sach_trung_tuyen:
            ts.in_thong_tin()