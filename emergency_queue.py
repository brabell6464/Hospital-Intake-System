class Patient:
    def __init__(self, name: str, urgency: int):
        self.name = name
        self.urgency = urgency

    def __repr__(self) -> str:
        return f"Patient(name={self.name!r}, urgency={self.urgency})"




class MinHeap:
    def __init__(self):
        self.data = []

    def _parent(self, i: int) -> int:
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        return 2 * i + 1

    def _right(self, i: int) -> int:
        return 2 * i + 2

    def heapify_up(self, index) -> None:
        while index > 0:
            parent_index = self._parent(index)
            if self.data[index].urgency < self.data[parent_index].urgency:
                self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]
                index = parent_index
            else:
                break

    def heapify_down(self, index) -> None:
        n = len(self.data)

        while True:
            left_index = self._left(index)
            right_index = self._right(index)

            smallest = index

            if left_index < n and self.data[left_index].urgency < self.data[smallest].urgency:
                smallest = left_index

            if right_index < n and self.data[right_index].urgency < self.data[smallest].urgency:
                smallest = right_index

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    def insert(self, patient) -> None:
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def print_heap(self) -> None:
       for p in self.data:
            print(f"{p.name} (urgency: {p.urgency})")

    def peek(self):
       if not self.data:
            return None
            return self.data[0]

    def remove_min(self):
        if not self.data:
            return None

        if len(self.data) == 1:
            return self.data.pop()

        min_patient = self.data[0]
        self.data[0] = self.data.pop()   
        self.heapify_down(0)
        return min_patient




# Test your MinHeap class here including edge cases
if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Alice", 5))
    heap.insert(Patient("Bob", 2))
    heap.insert(Patient("Charlie", 7))
    heap.insert(Patient("Diana", 1))

    print("Peek:", heap.peek())  # Diana (1)

    print("\nHeap contents (array order):")
    heap.print_heap()

    print("\nRemoving patients by priority:")
    while heap.peek() is not None:
        print(heap.remove_min())