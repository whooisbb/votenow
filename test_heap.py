from structures.max_heap import MaxHeap

heap = MaxHeap()

heap.insert(1, "Bambang", 25)
heap.insert(2, "Andi", 10)
heap.insert(3, "Rudi", 15)
heap.insert(4, "Deni", 40)

print("===== DATA HEAP =====")
heap.display()

print()

winner = heap.get_max()

print(
    f"Peringkat 1 : {winner.name}"
)
print(
    f"Jumlah Suara : {winner.votes}"
)

print()

print("===== RANKING =====")

ranking = heap.get_ranking()

for i, kandidat in enumerate(ranking, start=1):
    print(
        f"{i}. {kandidat.name} "
        f"({kandidat.votes} suara)"
    )