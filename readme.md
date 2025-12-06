# Порівняти алгоритми пошуку підрядка: 
* Боєра-Мура 
* Кнута-Морріса-Пратта 
* Рабіна-Карпа

# Результати:

=== Article 1 ===

Searching for beginning substring: 'ИСТАННЯ АЛГОРИТМІВ У'
----------------------------------------
Knut-Morris-Pratt    0.0000054890        
Boyer-Moore          0.0000047089        
Rabin-Karp           0.0000191455        

Searching for middle substring: 'и інтерполяції. Найе'
----------------------------------------
Knut-Morris-Pratt    0.0008088332        
Boyer-Moore          0.0001590568        
Rabin-Karp           0.0020968618        

Searching for end substring: 'oks/95351/522264/index.ht'
----------------------------------------
Knut-Morris-Pratt    0.0014755294        
Boyer-Moore          0.0002027455        
Rabin-Karp           0.0036716238        

Searching for non_existing substring: 'ThisSubstringDoesNotExist12345'
----------------------------------------
Knut-Morris-Pratt    0.0012091631        
Boyer-Moore          0.0001547807        
Rabin-Karp           0.0036708622        

=== Article 2 ===

Searching for beginning substring: 'ди та структури дани'
----------------------------------------
Knut-Morris-Pratt    0.0000045832        
Boyer-Moore          0.0000051094        
Rabin-Karp           0.0000165718        

Searching for middle substring: 'дставляють аргументи'
----------------------------------------
Knut-Morris-Pratt    0.0010079814        
Boyer-Moore          0.0002400954        
Rabin-Karp           0.0026039036        

Searching for end substring: 'ь 1. М.: Вильямс. 2013. 9'
----------------------------------------
Knut-Morris-Pratt    0.0018484042        
Boyer-Moore          0.0002821743        
Rabin-Karp           0.0050470983        

Searching for non_existing substring: 'ThisSubstringDoesNotExist12345'
----------------------------------------
Knut-Morris-Pratt    0.0016160306        
Boyer-Moore          0.0001988732        
Rabin-Karp           0.0052065022        


=== Summary of Results ===

--- article1 ---

Non_existing:
  Fastest algorithm: Boyer-Moore
  Time: 0.0001547807 seconds
  All results:
    Boyer-Moore: 0.0001547807 seconds
    Knut-Morris-Pratt: 0.0012091631 seconds
    Rabin-Karp: 0.0036708622 seconds

Beginning:
  Fastest algorithm: Boyer-Moore
  Time: 0.0000047089 seconds
  All results:
    Boyer-Moore: 0.0000047089 seconds
    Knut-Morris-Pratt: 0.0000054890 seconds
    Rabin-Karp: 0.0000191455 seconds

Middle:
  Fastest algorithm: Boyer-Moore
  Time: 0.0001590568 seconds
  All results:
    Boyer-Moore: 0.0001590568 seconds
    Knut-Morris-Pratt: 0.0008088332 seconds
    Rabin-Karp: 0.0020968618 seconds

End:
  Fastest algorithm: Boyer-Moore
  Time: 0.0002027455 seconds
  All results:
    Boyer-Moore: 0.0002027455 seconds
    Knut-Morris-Pratt: 0.0014755294 seconds
    Rabin-Karp: 0.0036716238 seconds

--- article2 ---

Non_existing:
  Fastest algorithm: Boyer-Moore
  Time: 0.0001988732 seconds
  All results:
    Boyer-Moore: 0.0001988732 seconds
    Knut-Morris-Pratt: 0.0016160306 seconds
    Rabin-Karp: 0.0052065022 seconds

Beginning:
  Fastest algorithm: Knut-Morris-Pratt
  Time: 0.0000045832 seconds
  All results:
    Knut-Morris-Pratt: 0.0000045832 seconds
    Boyer-Moore: 0.0000051094 seconds
    Rabin-Karp: 0.0000165718 seconds

Middle:
  Fastest algorithm: Boyer-Moore
  Time: 0.0002400954 seconds
  All results:
    Boyer-Moore: 0.0002400954 seconds
    Knut-Morris-Pratt: 0.0010079814 seconds
    Rabin-Karp: 0.0026039036 seconds

End:
  Fastest algorithm: Boyer-Moore
  Time: 0.0002821743 seconds
  All results:
    Boyer-Moore: 0.0002821743 seconds
    Knut-Morris-Pratt: 0.0018484042 seconds
    Rabin-Karp: 0.0050470983 seconds

# Висновки:
В більшості випадків найшвидшим алгоритмом виявився алгоритм Боєра-Мура.
Лише в одному випадку (пошук підрядка на початку тексту в статті 2) найшвидшим виявився алгоритм Кнута-Морріса-Пратта.
Алгоритм Рабіна-Карпа в усіх випадках показав найгірший результат за часом виконання.
