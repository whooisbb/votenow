"""
Implementasi Struktur Data:
- Singly Linked List

Digunakan untuk:
Menyimpan riwayat aktivitas voting.
"""


class LogNode:
    """
    Node untuk menyimpan data log voting.
    """

    def __init__(self, timestamp, voter, candidate):
        self.timestamp = timestamp
        self.voter = voter
        self.candidate = candidate
        self.next = None


class LinkedList:
    """
    Implementasi Singly Linked List.

    Kompleksitas:
    Insert : O(1)
    Display: O(n)
    """

    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, timestamp, voter, candidate):
        """
        Menambahkan log voting ke akhir list.

        Big O : O(1)
        """

        new_node = LogNode(
            timestamp,
            voter,
            candidate
        )

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def display(self):
        """
        Menampilkan seluruh log voting.

        Big O : O(n)
        """

        current = self.head

        while current:
            print(
                f"{current.timestamp} | "
                f"{current.voter} -> "
                f"{current.candidate}"
            )

            current = current.next

    def to_list(self):
        """
        Mengubah linked list menjadi list Python
        agar mudah ditampilkan di dashboard.
        """

        data = []

        current = self.head

        while current:
            data.append({
                "timestamp": current.timestamp,
                "voter": current.voter,
                "candidate": current.candidate
            })

            current = current.next

        return data

    def count(self):
        """
        Menghitung jumlah log.

        Big O : O(n)
        """

        total = 0

        current = self.head

        while current:
            total += 1
            current = current.next

        return total