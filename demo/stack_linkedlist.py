class Customer:
    def __init__(self, id, name, address):
        self.id = id
        self.name = name
        self.address = address

class Node:
    def __init__(self, cus: Customer):
        self.cus = cus
        self.next = None

class LinkedListCustomer:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, cus:Customer):
        new_cus = Node(cus)

        new_cus.next = self.head
        self.head = new_cus

        self.size += 1

    def pop(self):
        if self.is_empty():
            return None
        cus = self.head.cus
        self.head = self.head.next
        self.size -= 1
        return cus

    def peek(self):
        if self.is_empty():
            return Node
        return self.head.cus

    def is_empty(self):
        return self.head is None

    def _size(self):
        return self.size


c1 = Customer(1,"Cường","Thái Nguyên")
c2 = Customer(2,"Bình","Hải Phòng")
c3 = Customer(3,"Tiến","Ninh Bình")
c4 = Customer(4,"Nam","Hưng Yên")
c5 = Customer(5,"Ngọc","Phú Thọ")

ds = LinkedListCustomer()
ds.push(c1)
ds.push(c2)
ds.push(c3)
ds.push(c4)
ds.push(c5)

print("\nDanh sách khách hàng: ")
while not ds.is_empty():
    c = ds.pop()
    print(f"Mã khách hàng: {c.id} - Họ tên: {c.name} - Địa chỉ: {c.address}")