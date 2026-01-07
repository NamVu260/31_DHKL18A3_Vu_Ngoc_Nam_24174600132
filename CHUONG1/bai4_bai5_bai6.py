# Bai4
class Stack:
    def __init__(self, capacity):
        # Du lieu la mang (list) voi kich thuoc co dinh
        self.capacity = capacity
        self.data = []

    # Kiem tra ngan xep trong
    def isEmpty(self):
        return len(self.data) == 0

    # Kiem tra ngan xep day
    def isFull(self):
        return len(self.data) == self.capacity

    # Dua mot phan tu vao ngan xep
    def push(self, x):
        if not self.isFull():
            self.data.append(float(x))
        else:
            print("Ngan xep da day!")

    # Lay mot phan tu ra tu dinh ngan xep
    def pop(self):
        if not self.isEmpty():
            return self.data.pop()
        else:
            print("Ngan xep dang trong!")
            return None

# Chay thu
if __name__ == "__main__":
    s = Stack(5)
    s.push(10.5)
    s.push(20.7)
    print(f"Lay ra: {s.pop()}")
# Bai5
def count(self):
        # Tra ve so phan tu dang co tren ngan xep
        return len(self.data)
# Bai6
def print_stack(self):
        # In noi dung cua ngan xep
        if self.isEmpty():
            print("Stack trong.")
        else:
            print("Noi dung Stack:", self.data)

