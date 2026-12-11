class Customer:
    def __init__(self, id, name, address):
        self.id = id
        self.name = name
        self.address = address

class StackArray:
    def __init__(self):
        self.data = []

    def push(self, cus: Customer):
        self.data.append(cus)

    def pop(self):
        if self.is_empty():
            return None
        return self.data.pop()

    def is_empty(self):
        return len(self.data)==0

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]

    def _size(self):
        return len(self.data)

c1 = Customer(1,"Cường","Thái Nguyên")
c2 = Customer(2,"Bình","Hải Phòng")
c3 = Customer(3,"Tiến","Ninh Bình")
c4 = Customer(4,"Nam","Hưng Yên")
c5 = Customer(5,"Ngọc","Phú Thọ")

ds = StackArray()

ds.push(c1)
ds.push(c2)
ds.push(c3)
ds.push(c4)
ds.push(c5)

c = ds.peek();
print(f"Mã khách hàng: {c.id} - Họ tên: {c.name} - Địa chỉ: {c.address}")

print("\nDuyệt danh sách: ")
while not ds.is_empty():
    c = ds.pop()
    print(f"Mã khách hàng: {c.id} - Họ tên: {c.name} - Địa chỉ: {c.address}")