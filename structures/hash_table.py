class HashNode:
    """
    Node untuk menyimpan pasangan key dan value.
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value


class HashTable:
    """
    Implementasi Hash Table menggunakan
    metode Separate Chaining.
    """

    def __init__(self, size=100):
        # Menentukan ukuran tabel hash
        self.size = size

        # Membuat bucket kosong
        self.table = []

        for _ in range(size):
            self.table.append([])

    def hash_function(self, key):
        """
        Mengubah key menjadi index.
        """

        total = 0

        for char in str(key):
            total += ord(char)

        return total % self.size

    def insert(self, key, value):
        """
        Menambahkan data ke Hash Table.
        Jika key sudah ada maka value diperbarui.
        """

        index = self.hash_function(key)

        bucket = self.table[index]

        for node in bucket:
            if node.key == key:
                node.value = value
                return

        bucket.append(HashNode(key, value))

    def search(self, key):
        """
        Mencari value berdasarkan key.
        """

        index = self.hash_function(key)

        bucket = self.table[index]

        for node in bucket:
            if node.key == key:
                return node.value

        return None

    def delete(self, key):
        """
        Menghapus data berdasarkan key.
        """

        index = self.hash_function(key)

        bucket = self.table[index]

        for i in range(len(bucket)):
            if bucket[i].key == key:
                bucket.pop(i)
                return True

        return False