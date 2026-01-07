# Bai10
import math

class Diem:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

# Lop Elip ke thua tu lop Diem (Diem o day đóng vai trò là tâm Elip)
class Elip(Diem):
    def __init__(self, x=0, y=0, a=0, b=0):
        super().__init__(x, y)
        self.trục_a = a
        self.trục_b = b

    def nhap(self):
        print("--- Nhap thong tin Elip ---")
        self.x = float(input("Nhap toa do x cua tam: "))
        self.y = float(input("Nhap toa do y cua tam: "))
        self.trục_a = float(input("Nhap ban truc lon (a): "))
        self.trục_b = float(input("Nhap ban truc nho (b): "))

    def tinh_dien_tich(self):
        return math.pi * self.trục_a * self.trục_b

# Lop Duong Tron ke thua tu lop Elip
class DuongTron(Elip):
    def nhap(self):
        print("--- Nhap thong tin Duong Tron ---")
        self.x = float(input("Nhap toa do x cua tam: "))
        self.y = float(input("Nhap toa do y cua tam: "))
        self.ban_kinh = float(input("Nhap ban kinh r: "))
        # Trong duong tron, hai ban truc bang nhau va bang ban kinh
        self.trục_a = self.trục_b = self.ban_kinh

# --- Chay thu Bai 10 ---
if __name__ == "__main__":
    dt = DuongTron()
    dt.nhap()
    print(f"Dien tich hinh tron: {dt.tinh_dien_tich():.2f}")