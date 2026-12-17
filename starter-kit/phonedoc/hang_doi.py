"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng máy chờ kiểm tra của cửa hàng PhoneDoc.

Máy đến trước được kiểm tra trước. Mỗi phần tử trong hàng là mã bảo hành (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        moi = Node(value)
        if self.tail is None:
            self.head = moi
            self.tail = moi
        else:
            self.tail.next = moi
            self.tail = moi
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        val = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return val

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                if curr is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next
        return False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        return val

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        self.head = None
        self._size = 0
