def count_unique(arr):
    return len(set(arr))

def rearrange_array(arr):
    pos = [x for x in arr if x >= 0]
    neg = [x for x in arr if x < 0]
    return pos + neg

def main():
    m = int(input("Введення кількосі елементів масиву:"))
    a = []

    print("Введіть елемент масиву:")
    for i in range(m):
        a.append(int(input()))

    unique_count = count_unique(a)
    transformed = rearrange_array(a)

    print("Кількість різних чисел у масиві:", unique_count)
    print("Перетворений масив:", transformed)

main()

