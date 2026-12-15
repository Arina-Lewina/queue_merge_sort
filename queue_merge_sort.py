import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# Задание 1: класс Queue
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0


# Задание 2: моделирование обработки задач
def simulate_task_queue(tasks):
    q = Queue()
    for task_name, duration in tasks:
        q.enqueue((task_name, duration))

    current_time = 0
    print("=== Обработка задач в очереди ===")
    while not q.is_empty():
        task_name, duration = q.dequeue()
        current_time += duration
        print(f"Задача '{task_name}' выполнена. Время завершения: {current_time} сек.")
    print(f"Общее время выполнения: {current_time} сек.")


# Задание 3: сортировка слиянием
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
    return arr


# Сортировка пузырьком для сравнения (Задание 4)
def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


if __name__ == "__main__":
    # Задание 1
    print("=== Задание 1: класс Queue ===")
    q = Queue()
    q.enqueue("A")
    q.enqueue("B")
    print("Peek:", q.peek())       # A
    print("Dequeue:", q.dequeue()) # A
    print("Is empty:", q.is_empty())  # False
    q.dequeue()
    print("Is empty:", q.is_empty())  # True

    # Задание 2
    simulate_task_queue([("Задача 1", 2), ("Задача 2", 3), ("Задача 3", 1)])

    # Задание 3
    print("\n=== Задание 3: MergeSort ===")
    arr = [38, 27, 43, 3, 9, 82, 10]
    print("Исходный:", arr)
    print("Отсортированный:", merge_sort(arr.copy()))

    # Задание 4
    print("\n=== Задание 4: Сравнение MergeSort и BubbleSort ===")
    sizes = [10, 100, 500, 1000]
    merge_times = []
    bubble_times = []

    for size in sizes:
        data = [random.randint(1, 100000) for _ in range(size)]

        start = time.perf_counter()
        merge_sort(data.copy())
        merge_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        bubble_sort(data.copy())
        bubble_times.append(time.perf_counter() - start)

        print(
            f"n={size}: "
            f"MergeSort={merge_times[-1]:.6f} с, "
            f"BubbleSort={bubble_times[-1]:.6f} с"
        )

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, merge_times, marker="o", label="MergeSort O(n log n)")
    plt.plot(sizes, bubble_times, marker="s", label="BubbleSort O(n²)")
    plt.title("Сравнение MergeSort и пузырьковой сортировки")
    plt.xlabel("Размер списка (n)")
    plt.ylabel("Время выполнения (сек)")
    plt.legend()
    plt.grid(True)
    plt.savefig("queue_merge_sort_comparison.png")
    print("\nГрафик сохранён в queue_merge_sort_comparison.png")