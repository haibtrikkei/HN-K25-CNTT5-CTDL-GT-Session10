class Customer:
    def __init__(self, id, name, address):
        self.id = id
        self.name = name
        self.address = address

class Node:
    def __init__(self, cus: Customer):
        self.cus = cus
        self.next = None

class QueueLinkestList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, cus: Customer):
        new_cus = Node(cus)

        if self.tail is None:
            self.head = self.tail = new_cus
        else:
            self.tail.next = new_cus
            self.tail = new_cus
        self.size += 1

    def dequeue(self):
        if self.head is None:
            return Node
        cus = self.head.cus
        self.head = self.head.next       
        if self.head is None:
            self.tail = None
        self.size -= 1
        return cus

    def is_empty(self):
        return self.head is None

    def _size(self):
        return self.size


c1 = Customer(1,"Cường","Thái Nguyên")
c2 = Customer(2,"Bình","Hải Phòng")
c3 = Customer(3,"Tiến","Ninh Bình")
c4 = Customer(4,"Nam","Hưng Yên")
c5 = Customer(5,"Ngọc","Phú Thọ")

ds = QueueLinkestList()

ds.enqueue(c1)
ds.enqueue(c2)
ds.enqueue(c3)
ds.enqueue(c4)
ds.enqueue(c5)

print("\nDanh sách khách hàng: ")
while not ds.is_empty():
    c = ds.dequeue()
    print(f"Mã khách hàng: {c.id} - Họ tên: {c.name} - Địa chỉ: {c.address}")