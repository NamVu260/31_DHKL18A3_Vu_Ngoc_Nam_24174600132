# Bai3
class PS:
    def __init__(self):
        # Cac thuoc tinh: tu so va mau so
        self.tu_so = 0
        self.mau_so = 1 # Mac dinh mau so bang 1 de phan so hop le

    # Phuong thuc: Kiem tra tinh hop le cua phan so (mau so phai khac 0)
    def kiem_tra_hop_le(self):
        if self.mau_so != 0:
            return True
        else:
            return False

    # Phuong thuc: Nhap phan so
    def nhap_phan_so(self):
        self.tu_so = int(input("Nhap tu so: "))
        # Nhap mau so va kiem tra cho den khi hop le
        while True:
            self.mau_so = int(input("Nhap mau so (khac 0): "))
            if self.kiem_tra_hop_le():
                break
            else:
                print("Mau so khong hop le! Vui long nhap lai.")

    # Phuong thuc: In phan so ra man hinh
    def in_phan_so(self):
        if self.mau_so == 1:
            print(f"Ket qua phan so: {self.tu_so}")
        else:
            print(f"Ket qua phan so: {self.tu_so}/{self.mau_so}")

# --- Chuong trinh chinh ---
if __name__ == "__main__":
    p = PS()
    print("--- Nhap thong tin phan so ---")
    p.nhap_phan_so()
    p.in_phan_so()