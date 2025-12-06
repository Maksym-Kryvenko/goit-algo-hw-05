# Завдання 3

# Порівняйте ефективність алгоритмів пошуку підрядка: Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа на основі двох текстових файлів 
# (стаття 1, стаття 2). Використовуючи timeit, треба виміряти час виконання кожного алгоритму для двох видів підрядків: 
# одного, що дійсно існує в тексті, та іншого — вигаданого (вибір підрядків за вашим бажанням). На основі отриманих даних 
# визначте найшвидший алгоритм для кожного тексту окремо та в цілому.

# Програмно реалізовано алгоритми пошуку підрядка: Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа.
# На основі виконання кожного з трьох алгоритмів визначено найшвидший алгоритм для кожного з двох текстів.
# Зроблено висновки щодо швидкостей алгоритмів для кожного тексту окремо та в цілому. Висновки оформлено у вигляді документа формату markdown.


###################################
# Алгоритм Кнута-Морріса-Пратта
###################################
from ast import pattern


def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1  # якщо підрядок не знайдено

###################################
# Алгоритм Боєра-Мура
###################################
def build_shift_table(pattern):
    """Створити таблицю зсувів для алгоритму Боєра-Мура."""
    table = {}
    length = len(pattern)
    # Для кожного символу в підрядку встановлюємо зсув рівний довжині підрядка
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    # Якщо символу немає в таблиці, зсув буде дорівнювати довжині підрядка
    table.setdefault(pattern[-1], length)
    return table

def boyer_moore_search(text, pattern):
    # Створюємо таблицю зсувів для патерну (підрядка)
    shift_table = build_shift_table(pattern)
    i = 0  # Ініціалізуємо початковий індекс для основного тексту
    # Проходимо по основному тексту, порівнюючи з підрядком
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1  # Починаємо з кінця підрядка

        # Порівнюємо символи від кінця підрядка до його початку
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1  # Зсуваємось до початку підрядка
        # Якщо весь підрядок збігається, повертаємо його позицію в тексті
        if j < 0:
            return i  # Підрядок знайдено

        # Зсуваємо індекс i на основі таблиці зсувів
        # Це дозволяє "перестрибувати" над неспівпадаючими частинами тексту
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    # Якщо підрядок не знайдено, повертаємо -1
    return -1

###############################
# Алгоритм Рабіна-Карпа
###############################
def polynomial_hash(s, base=256, modulus=101):
    """
    Повертає поліноміальний хеш рядка s.
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    # Довжини основного рядка та підрядка пошуку
    substring_length = len(substring)
    main_string_length = len(main_string)
    
    # Базове число для хешування та модуль
    base = 256 
    modulus = 101  
    
    # Хеш-значення для підрядка пошуку та поточного відрізка в основному рядку
    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)
    
    # Попереднє значення для перерахунку хешу
    h_multiplier = pow(base, substring_length - 1) % modulus
    
    # Проходимо крізь основний рядок
    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1

####################################
def timeit_search(search_function, text, pattern, iterations=1):
    import timeit
    timer = timeit.Timer(lambda: search_function(text, pattern))
    time_taken = timer.timeit(number=iterations)
    average_time = time_taken / iterations
    return average_time

texts = []
with open("article1.txt", "r", encoding="Windows-1251") as file1:
    texts.append(file1.read())
with open("article2.txt", "r", encoding="utf-8") as file2:
    texts.append(file2.read())

results = {
    "article1": {
        "Knut-Morris-Pratt": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        },
        "Boyer-Moore": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        },
        "Rabin-Karp": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        }
    },
    "article2": {
        "Knut-Morris-Pratt": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        },
        "Boyer-Moore": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        },
        "Rabin-Karp": {
            "non_existing": [],
            "beginning": [],
            "middle": [],
            "end": [],
        }
    }
}

for i, text in enumerate(texts, start=1):
    existing_beginning = text[5:25]
    mid_index = len(text) // 2
    existing_middle = text[mid_index:mid_index + 20]
    existing_end = text[-30:-5]
    non_existing = "ThisSubstringDoesNotExist12345"

    print(f"\n=== Article {i} ===")
    for position, target in [("beginning", existing_beginning), ("middle", existing_middle), ("end", existing_end), ("non_existing", non_existing)]:
        print(f"\nSearching for {position} substring: '{target}'")

        print("-" * 40)

        kmp = timeit_search(kmp_search, text, target, iterations=1000)
        results[f"article{i}"]["Knut-Morris-Pratt"][position].append(kmp)
        print(f"{'Knut-Morris-Pratt':<20} {kmp:<20.10f}")
        bm = timeit_search(boyer_moore_search, text, target, iterations=1000)
        results[f"article{i}"]["Boyer-Moore"][position].append(bm)
        print(f"{'Boyer-Moore':<20} {bm:<20.10f}")
        rk = timeit_search(rabin_karp_search, text, target, iterations=1000)
        results[f"article{i}"]["Rabin-Karp"][position].append(rk)
        print(f"{'Rabin-Karp':<20} {rk:<20.10f}")

print("\n\n=== Summary of Results ===")
for article, algorithms in results.items():
    print(f"\n--- {article} ---")
    
    # Prepare data for comparison
    positions_data = {}
    for algorithm, positions in algorithms.items():
        for position, times in positions.items():
            avg_time = sum(times) / len(times) if times else float('inf')
            if position not in positions_data:
                positions_data[position] = []
            positions_data[position].append((algorithm, avg_time))
    
    # Find and print the fastest algorithm for each position
    for position, algorithm_times in positions_data.items():
        fastest = min(algorithm_times, key=lambda x: x[1])
        print(f"\n{position.capitalize()}:")
        print(f"  Fastest algorithm: {fastest[0]}")
        print(f"  Time: {fastest[1]:.10f} seconds")
        print(f"  All results:")
        for algo, time in sorted(algorithm_times, key=lambda x: x[1]):
            print(f"    {algo}: {time:.10f} seconds")