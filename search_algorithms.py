import timeit
import os
from kmp import kmp_search
from bm import boyer_moore_search
from rk import rabin_karp_search


def get_text_from_file(filename):
    current_dir = os.path.dirname(__file__)
    full_path = os.path.join(current_dir, filename)

    encodings = ['utf-8', 'cp1251', 'utf-8-sig']

    for enc in encodings:
        try:
            with open(full_path, 'r', encoding=enc) as file:
                return file.read()
        except UnicodeDecodeError:
            continue  
            
    raise UnicodeError(f"Не вдалося прочитати файл {filename} у жодному з кодувань: {encodings}")


if __name__ == "__main__":
    text1 = get_text_from_file("article1.txt")
    text2 = get_text_from_file("article2.txt")

    true_patern1 = "цей алгоритм від двійкового пошуку"
    fake_patern1 = "fake pattern for article1"

    true_patern2 = "часі генерації сесій у варіантів з"
    fake_patern2 = "fake pattern for article2"

    data = [
        {
            "name": "Стаття 1", 
            "text": text1, 
            "patterns": [("Існуючий", true_patern1), ("Вигаданий", fake_patern1)]
        },
        {
            "name": "Стаття 2", 
            "text": text2, 
            "patterns": [("Існуючий", true_patern2), ("Вигаданий", fake_patern2)]
        }
    ]

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search)
    ]

    for article in data:
        print(f"\nРЕЗУЛЬТАТИ ДЛЯ: {article['name']}")
        
        for p_label, p_value in article['patterns']:
            print(f"\nТип підрядка: {p_label}")
            print(f"   Текст пошуку: '{p_value}'")
            print(f"{'-' * 60}")
            print(f"{'Алгоритм':<20} | {'Індекс':<10} | {'Час (сек)':<10}")
            print(f"{'-' * 60}")
            
            for alg_name, alg_func in algorithms:
                time = timeit.timeit(lambda: alg_func(article['text'], p_value), number=10)
                
                index = alg_func(article['text'], p_value)
                res_display = index if index != -1 else "Немає"
                
                print(f"{alg_name:<20} | {res_display:<10} | {time:.5f}")
