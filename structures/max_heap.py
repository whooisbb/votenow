"""
Nama  : Bambang Irwansyah Kustiaman
NIM   : 250514024
Proyek: VoteNow

Implementasi Struktur Data:
- Max Heap

Digunakan untuk:
Menampilkan ranking kandidat berdasarkan jumlah suara.
"""


class CandidateNode:
    """
    Node kandidat yang disimpan dalam heap.
    """

    def __init__(self, candidate_id, name, votes):
        self.candidate_id = candidate_id
        self.name = name
        self.votes = votes


class MaxHeap:
    """
    Implementasi Max Heap menggunakan list.

    Kompleksitas:
    Insert      : O(log n)
    Get Max     : O(1)
    Extract Max : O(log n)
    """

    def __init__(self):
        self.heap = []

    def parent(self, index):
        return (index - 1) // 2

    def left_child(self, index):
        return (2 * index) + 1

    def right_child(self, index):
        return (2 * index) + 2

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def heapify_up(self, index):
        """
        Menjaga sifat Max Heap setelah insert.
        """

        while index > 0:
            parent_index = self.parent(index)

            if self.heap[index].votes > self.heap[parent_index].votes:
                self.swap(index, parent_index)
                index = parent_index
            else:
                break

    def heapify_down(self, index):
        """
        Menjaga sifat Max Heap setelah extract.
        """

        largest = index

        left = self.left_child(index)
        right = self.right_child(index)

        if (
            left < len(self.heap)
            and self.heap[left].votes > self.heap[largest].votes
        ):
            largest = left

        if (
            right < len(self.heap)
            and self.heap[right].votes > self.heap[largest].votes
        ):
            largest = right

        if largest != index:
            self.swap(index, largest)
            self.heapify_down(largest)

    def insert(self, candidate_id, name, votes):
        """
        Menambahkan kandidat ke heap.

        Big O : O(log n)
        """

        node = CandidateNode(
            candidate_id,
            name,
            votes
        )

        self.heap.append(node)

        self.heapify_up(
            len(self.heap) - 1
        )

    def get_max(self):
        """
        Mengambil kandidat dengan suara terbanyak.

        Big O : O(1)
        """

        if not self.heap:
            return None

        return self.heap[0]

    def extract_max(self):
        """
        Menghapus dan mengambil kandidat
        dengan suara terbanyak.

        Big O : O(log n)
        """

        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]

        self.heap[0] = self.heap.pop()

        self.heapify_down(0)

        return root

    def display(self):
        """
        Menampilkan seluruh isi heap.
        """

        for node in self.heap:
            print(
                f"{node.name} - {node.votes} suara"
            )

    def get_ranking(self):
        """
        Mengambil ranking kandidat
        tanpa merusak heap asli.

        Big O : O(n log n)
        """

        temp_heap = MaxHeap()

        for node in self.heap:
            temp_heap.insert(
                node.candidate_id,
                node.name,
                node.votes
            )

        ranking = []

        while len(temp_heap.heap) > 0:
            ranking.append(
                temp_heap.extract_max()
            )

        return ranking