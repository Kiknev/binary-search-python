def parse_numbers(s: str):
    # Перетворює рядок "1, -5, 9" -> [1, -5, 9]
    parts = s.split(",")
    nums = []
    for p in parts:
        p = p.strip()
        if p == "":
            continue
        nums.append(int(p))
    return nums

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    step = 1

    while left <= right:
        mid = (left + right) // 2
        print(f"Крок {step}: left={left}, right={right}, mid={mid}, arr[mid]={arr[mid]}")
        step += 1

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# ====== Ввід даних ======
raw_list = input("Введіть список чисел через кому (наприклад: -5, 9, 0, -32, 45, 39):\n")
target = int(input("Введіть число, яке потрібно знайти (наприклад: 45):\n"))

nums = parse_numbers(raw_list)
sorted_nums = sorted(nums)

print("\nВідсортований масив:", sorted_nums)
print("Починаю бінарний пошук...\n")

idx = binary_search(sorted_nums, target)

if idx != -1:
    print(f"\n✅ Число {target} знайдено! Індекс у відсортованому масиві: {idx}")
else:
    print(f"\n❌ Число {target} НЕ знайдено у відсортованому масиві.")
