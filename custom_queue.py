class QueueNode:
    """Simpul internal untuk antrean BFS."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """Implementasi ADT Queue berbasis Linked List dari scratch."""

    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def is_empty(self):
        """Memeriksa apakah antrean kosong."""
        return self.front is None

    def enqueue(self, data):
        """Menambahkan elemen ke belakang antrean dalam waktu O(1)."""
        new_node = QueueNode(data)
        if self.is_empty():
            self.front = new_node
        else:
            self.rear.next = new_node
        self.rear = new_node
        self._size += 1

    def dequeue(self):
        """Mengeluarkan elemen dari depan antrean dalam waktu O(1)."""
        if self.is_empty():
            raise IndexError("Queue Underflow: Antrean kosong!")
        removed_data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self._size -= 1
        return removed_data