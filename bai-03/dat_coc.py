PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def get(self, index):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        pos = 0
        current = self.head
        while current is not None:
            if pos == index:
                return current.value
            pos += 1
            current = current.next
        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            node = Node(value, self.head)
            self.head = node
            if self.tail is None:
                self.tail = node
            return
        prev = self.head
        step = 0
        while prev is not None and step < index - 1:
            prev = prev.next
            step += 1
        if prev is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        node = Node(value, prev.next)
        prev.next = node
        if node.next is None:
            self.tail = node

    def remove_at(self, index):
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            val = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return val
        prev = self.head
        step = 0
        while prev is not None and step < index - 1:
            prev = prev.next
            step += 1
        if prev is None or prev.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        target = prev.next
        prev.next = target.next
        if target is self.tail:
            self.tail = prev
        return target.value


def make_list():
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    code = text.strip().upper()
    if len(code) != 5 or code[:2] != "KH":
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    for ch in code[2:]:
        if not ("0" <= ch <= "9"):
            raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    try:
        pos = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if pos < 1 or pos > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos


def deposit(customers, text):
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    code = check_code(customers, text)
    pos = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos - 1, code)
    return code, pos


def cancel_at(customers, position_text):
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos = parse_position(position_text, n)
    code = customers.remove_at(pos - 1)
    return code, pos


def page(customers, start_text):
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, n)
    result = []
    current = customers.head
    pos = 1
    while current is not None and pos < start:
        current = current.next
        pos += 1
    taken = 0
    while current is not None and taken < PAGE_SIZE:
        result.append((pos, current.value))
        current = current.next
        pos += 1
        taken += 1
    return result