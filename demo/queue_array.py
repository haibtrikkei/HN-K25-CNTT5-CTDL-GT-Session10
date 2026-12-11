class Customer:
    def __init__(self, id, name, address):
        self.id = id
        self.name = name
        self.address = address

class QueueArray:
    def __init__(self):
        self.data = []


    def enqueue(self, cus: Customer):
        self.data.append(cus)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.data.pop(0)

    def is_empty(self):
        return len(self.data) == 0

    def peek(self):
        if self.is_empty():
            return None
        return self.data[0]

    def _size(self):
        return len(self.data)


c1 = Customer(1,"Cường","Thái Nguyên")
c2 = Customer(2,"Bình","Hải Phòng")
c3 = Customer(3,"Tiến","Ninh Bình")
c4 = Customer(4,"Nam","Hưng Yên")
c5 = Customer(5,"Ngọc","Phú Thọ")

ds = QueueArray()
ds.enqueue(c1)
ds.enqueue(c2)
ds.enqueue(c3)
ds.enqueue(c4)
ds.enqueue(c5)

print("\nDanh sách khách hàng: ")
while not ds.is_empty():
    c = ds.dequeue()
    print(f"Mã khách hàng: {c.id} - Họ tên: {c.name} - Địa chỉ: {c.address}")