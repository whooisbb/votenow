from structures.hash_table import HashTable

# Membuat objek Hash Table
ht = HashTable()

# Menambahkan data
ht.insert("250514024", True)
ht.insert("250514030", False)

# Menguji pencarian data
print("250514024 =", ht.search("250514024"))
print("250514030 =", ht.search("250514030"))
print("250514999 =", ht.search("250514999"))