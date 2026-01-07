# Bai7
class Date:
    # Ham tao voi 3 tham so co gia tri mac dinh (ngay 1 thang 1 nam 2024)
    def __init__(self, day=1, month=1, year=2024):
        self.day = day
        self.month = month
        self.year = year

    # Phuong thuc kiem tra nam nhuan
    def is_leap_year(self):
        return (self.year % 4 == 0 and self.year % 100 != 0) or (self.year % 400 == 0)

    # Phuong thuc lay so ngay trong thang
    def days_in_month(self):
        months_31 = [1, 3, 5, 7, 8, 10, 12]
        if self.month in months_31:
            return 31
        elif self.month == 2:
            return 29 if self.is_leap_year() else 28
        else:
            return 30

    # Phuong thuc display de in thong tin ngay ra man hinh
    def display(self):
        print(f"Ngay hien tai: {self.day:02d}/{self.month:02d}/{self.year}")

    # Phuong thuc next de tinh ngay tiep theo
    def next_day(self):
        # Tang ngay len 1
        self.day += 1
        
        # Neu ngay vuot qua so ngay trong thang
        if self.day > self.days_in_month():
            self.day = 1
            self.month += 1
            
            # Neu thang vuot qua 12 thi tang nam
            if self.month > 12:
                self.month = 1
                self.year += 1
        
        print("Da chuyen sang ngay tiep theo.")

# --- Chuong trinh chinh ---
if __name__ == "__main__":
    # Khoi tao voi gia tri mac dinh hoac tu nhap
    d = Date(31, 12, 2024)
    d.display()
    
    # Tinh ngay tiep theo
    d.next_day()
    d.display()