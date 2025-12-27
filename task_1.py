import random
import timeit
from statistics import median


def insertion_sort(a: list[int]) -> list[int]:
    # сортування вставками (Insertion sort)
    b = a.copy()
    for i in range(1, len(b)):
        x = b[i]
        j = i - 1
        while j >= 0 and b[j] > x:
            b[j + 1] = b[j]
            j -= 1
        b[j + 1] = x
    return b


def merge_sort(a: list[int]) -> list[int]:
    # сортування злиттям (Merge sort)
    n = len(a)
    if n <= 1:
        return a.copy()

    mid = n // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    i = j = 0
    out: list[int] = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def timsort(a: list[int]) -> list[int]:
    # вбудоване сортування Python (Timsort)
    b = a.copy()
    b.sort()
    return b


def make_data(n: int, kind: str, rng: random.Random) -> list[int]:
    # генеруємо набір даних для тесту
    if kind == "random":
        return [rng.randrange(0, n * 10) for _ in range(n)]
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n - 1, -1, -1))
    if kind == "almost_sorted":
        b = list(range(n))
        swaps = max(1, n // 50)  # ~2% випадкових перестановок
        for _ in range(swaps):
            i = rng.randrange(n)
            j = rng.randrange(n)
            b[i], b[j] = b[j], b[i]
        return b
    raise ValueError("Unknown kind")


def bench(func, data: list[int], repeat: int) -> float:
    # замір часу виконання через timeit (беремо медіану повторів)
    t = timeit.Timer(lambda: func(data))
    return median(t.repeat(repeat=repeat, number=1))


def fmt_seconds(x: float) -> str:
    return f"{x:.6f}s"


def main() -> None:
    rng = random.Random(42)

    sizes = [200, 500, 1000, 2000, 4000, 8000, 10000]
    kinds = ["random", "sorted", "reversed", "almost_sorted"]

    # однаковий repeat для всіх алгоритмів (Insertion може бути повільним на великих n)
    repeat = 4

    algos = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Timsort", timsort),
    ]

    print("Порівняння сортувань (median, timeit)")
    print("-" * 78)
    print(f"[i] repeat = {repeat}")
    print("-" * 78)

    for kind in kinds:
        print(f"\nНабір даних: {kind}")
        print(f"{'n':>6} | {'Insertion':>12} | {'Merge':>12} | {'Timsort':>12} | {'Timsort vs Merge':>16}")
        print("-" * 78)

        for n in sizes:
            data = make_data(n, kind, rng)
            truth = sorted(data)

            times: dict[str, float] = {}
            for name, fn in algos:
                # перевірка коректності (поза заміром часу)
                if fn(data) != truth:
                    raise RuntimeError(f"Невірне сортування: {name}, n={n}, kind={kind}")

                times[name] = bench(fn, data, repeat)

            ins_s = fmt_seconds(times["Insertion"])
            mer_s = fmt_seconds(times["Merge"])
            tim_s = fmt_seconds(times["Timsort"])

            ratio_s = f"{(times['Merge'] / times['Timsort']):.2f}x"
            print(f"{n:>6} | {ins_s:>12} | {mer_s:>12} | {tim_s:>12} | {ratio_s:>16}")


if __name__ == "__main__":
    main()