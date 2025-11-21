#!/usr/bin/env python3
"""
Модуль для подсчета простых чисел с использованием решета Эратосфена.

Этот модуль реализует классический алгоритм решета Эратосфена для нахождения
всех простых чисел до заданного предела. Включает замеры производительности
и полное покрытие тестами.
"""

import time
from typing import List, Tuple
import sys


def sieve_of_eratosthenes(limit: int) -> List[int]:
    """
    Реализует решето Эратосфена для нахождения всех простых чисел до limit.

    Алгоритм:
    1. Создает булев массив is_prime размером limit+1, инициализированный True
    2. Помечает 0 и 1 как составные числа
    3. Для каждого числа p от 2 до sqrt(limit):
       - Если p простое, помечает все его кратные как составные
    4. Собирает все числа, оставшиеся помеченными как простые

    Args:
        limit: Верхняя граница диапазона для поиска простых чисел (включительно).
               Должно быть >= 0.

    Returns:
        Отсортированный список всех простых чисел от 2 до limit включительно.
        Возвращает пустой список, если limit < 2.

    Raises:
        TypeError: Если limit не является целым числом.
        ValueError: Если limit отрицательный или слишком большой.

    Examples:
        >>> sieve_of_eratosthenes(10)
        [2, 3, 5, 7]
        >>> sieve_of_eratosthenes(2)
        [2]
        >>> sieve_of_eratosthenes(1)
        []

    Time Complexity: O(n log log n)
    Space Complexity: O(n)
    """
    # Валидация входных данных
    if not isinstance(limit, int):
        raise TypeError(f"limit должен быть целым числом, получен {type(limit).__name__}")

    if limit < 0:
        raise ValueError(f"limit не может быть отрицательным, получен {limit}")

    # Проверка на слишком большое значение (чтобы избежать переполнения памяти)
    MAX_LIMIT = 100_000_000  # 100 миллионов
    if limit > MAX_LIMIT:
        raise ValueError(
            f"limit слишком большой ({limit}). Максимальное значение: {MAX_LIMIT}"
        )

    # Edge case: если limit меньше 2, простых чисел нет
    if limit < 2:
        return []

    # Инициализация массива: True означает "потенциально простое"
    is_prime: List[bool] = [True] * (limit + 1)

    # 0 и 1 не являются простыми числами
    is_prime[0] = is_prime[1] = False

    # Реализация решета Эратосфена
    # Достаточно проверить до sqrt(limit), так как все составные числа
    # имеют делитель <= sqrt(n)
    p = 2
    while p * p <= limit:
        # Если is_prime[p] не изменен, то p - простое число
        if is_prime[p]:
            # Помечаем все кратные p как составные
            # Оптимизация: начинаем с p*p, так как меньшие кратные
            # уже обработаны предыдущими простыми числами
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
        p += 1

    # Собираем все простые числа
    primes: List[int] = [num for num in range(2, limit + 1) if is_prime[num]]

    return primes


def count_primes(limit: int) -> Tuple[int, List[int]]:
    """
    Подсчитывает количество простых чисел до limit с использованием решета Эратосфена.

    Args:
        limit: Верхняя граница диапазона для поиска простых чисел.

    Returns:
        Кортеж из двух элементов:
        - Количество найденных простых чисел
        - Список всех найденных простых чисел

    Raises:
        TypeError: Если limit не является целым числом.
        ValueError: Если limit отрицательный или слишком большой.

    Examples:
        >>> count, primes = count_primes(10)
        >>> count
        4
        >>> primes
        [2, 3, 5, 7]
    """
    primes = sieve_of_eratosthenes(limit)
    return len(primes), primes


def measure_execution_time(limit: int, verbose: bool = True) -> Tuple[int, float]:
    """
    Измеряет время выполнения подсчета простых чисел до limit.

    Args:
        limit: Верхняя граница диапазона для поиска простых чисел.
        verbose: Если True, выводит детальную информацию на экран.

    Returns:
        Кортеж из двух элементов:
        - Количество найденных простых чисел
        - Время выполнения в секундах

    Raises:
        TypeError: Если limit не является целым числом.
        ValueError: Если limit отрицательный или слишком большой.
    """
    if verbose:
        print(f"Запуск решета Эратосфена для поиска простых чисел до {limit:,}...")
        print("-" * 60)

    start_time = time.perf_counter()

    try:
        count, _ = count_primes(limit)
    except (TypeError, ValueError) as e:
        if verbose:
            print(f"Ошибка: {e}")
        raise

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    if verbose:
        print(f"Найдено простых чисел: {count:,}")
        print(f"Время выполнения: {execution_time:.6f} секунд")
        print(f"Скорость: {limit / execution_time:,.0f} чисел/секунду")
        print("-" * 60)

    return count, execution_time


def main() -> None:
    """
    Основная функция программы.

    Вычисляет количество простых чисел до 1_000_000 и выводит
    время выполнения и статистику.
    """
    try:
        limit = 1_000_000
        count, execution_time = measure_execution_time(limit, verbose=True)

        # Дополнительная статистика
        print("\nДополнительная информация:")
        print(f"  Процент простых чисел: {(count / limit * 100):.2f}%")
        print(f"  Использовано памяти (примерно): {(limit + 1) / (1024 * 1024):.2f} МБ")

    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
        sys.exit(130)
    except Exception as e:
        print(f"\n\nНеожиданная ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()


# ============================================================================
# ТЕСТЫ С PYTEST
# ============================================================================
# Для запуска тестов: pytest sieve_of_eratosthenes.py -v
# ============================================================================

import pytest


class TestSieveOfEratosthenes:
    """Набор тестов для функции sieve_of_eratosthenes."""

    def test_basic_case(self):
        """Тест базового случая с малым пределом."""
        result = sieve_of_eratosthenes(10)
        assert result == [2, 3, 5, 7], "Простые числа до 10: 2, 3, 5, 7"

    def test_first_prime(self):
        """Тест минимального случая с одним простым числом."""
        result = sieve_of_eratosthenes(2)
        assert result == [2], "Единственное простое число до 2 - это 2"

    def test_no_primes(self):
        """Тест случая, когда простых чисел нет."""
        assert sieve_of_eratosthenes(0) == [], "Нет простых чисел до 0"
        assert sieve_of_eratosthenes(1) == [], "Нет простых чисел до 1"

    def test_primes_up_to_20(self):
        """Тест простых чисел до 20."""
        result = sieve_of_eratosthenes(20)
        expected = [2, 3, 5, 7, 11, 13, 17, 19]
        assert result == expected, f"Ожидается {expected}, получено {result}"

    def test_primes_up_to_100(self):
        """Тест простых чисел до 100."""
        result = sieve_of_eratosthenes(100)
        # Первые простые числа до 100
        assert 2 in result
        assert 97 in result  # 97 - самое большое простое до 100
        assert len(result) == 25, "До 100 должно быть 25 простых чисел"

    def test_large_limit(self):
        """Тест с большим пределом (производительность)."""
        result = sieve_of_eratosthenes(10_000)
        assert len(result) == 1229, "До 10,000 должно быть 1229 простых чисел"
        assert result[0] == 2
        assert result[-1] == 9973

    def test_invalid_type_string(self):
        """Тест с неверным типом данных (строка)."""
        with pytest.raises(TypeError, match="должен быть целым числом"):
            sieve_of_eratosthenes("100")  # type: ignore

    def test_invalid_type_float(self):
        """Тест с неверным типом данных (float)."""
        with pytest.raises(TypeError, match="должен быть целым числом"):
            sieve_of_eratosthenes(100.5)  # type: ignore

    def test_invalid_type_none(self):
        """Тест с неверным типом данных (None)."""
        with pytest.raises(TypeError, match="должен быть целым числом"):
            sieve_of_eratosthenes(None)  # type: ignore

    def test_negative_limit(self):
        """Тест с отрицательным пределом."""
        with pytest.raises(ValueError, match="не может быть отрицательным"):
            sieve_of_eratosthenes(-10)

    def test_too_large_limit(self):
        """Тест со слишком большим пределом."""
        with pytest.raises(ValueError, match="слишком большой"):
            sieve_of_eratosthenes(200_000_000)

    def test_known_primes(self):
        """Тест с проверкой известных простых чисел."""
        result = sieve_of_eratosthenes(50)
        known_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        assert result == known_primes

    def test_no_composites(self):
        """Тест, что в результате нет составных чисел."""
        result = sieve_of_eratosthenes(30)
        composites = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25, 26, 27, 28, 30]
        for composite in composites:
            assert composite not in result, f"Составное число {composite} не должно быть в результате"


class TestCountPrimes:
    """Набор тестов для функции count_primes."""

    def test_count_basic(self):
        """Тест подсчета простых чисел."""
        count, primes = count_primes(10)
        assert count == 4, "До 10 должно быть 4 простых числа"
        assert len(primes) == count, "Длина списка должна совпадать с подсчетом"

    def test_count_no_primes(self):
        """Тест подсчета когда простых чисел нет."""
        count, primes = count_primes(1)
        assert count == 0
        assert primes == []

    def test_count_large(self):
        """Тест подсчета с большим пределом."""
        count, primes = count_primes(1000)
        assert count == 168, "До 1000 должно быть 168 простых чисел"
        assert len(primes) == 168

    def test_count_returns_tuple(self):
        """Тест, что функция возвращает кортеж."""
        result = count_primes(10)
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert isinstance(result[0], int)
        assert isinstance(result[1], list)


class TestMeasureExecutionTime:
    """Набор тестов для функции measure_execution_time."""

    def test_measure_execution(self):
        """Тест измерения времени выполнения."""
        count, execution_time = measure_execution_time(1000, verbose=False)
        assert count == 168, "До 1000 должно быть 168 простых чисел"
        assert execution_time > 0, "Время выполнения должно быть положительным"
        assert isinstance(execution_time, float)

    def test_measure_execution_small(self):
        """Тест измерения времени для малого предела."""
        count, execution_time = measure_execution_time(10, verbose=False)
        assert count == 4
        assert execution_time >= 0

    def test_measure_execution_verbose(self, capsys):
        """Тест вывода информации при verbose=True."""
        measure_execution_time(100, verbose=True)
        captured = capsys.readouterr()
        assert "Запуск решета Эратосфена" in captured.out
        assert "Найдено простых чисел:" in captured.out
        assert "Время выполнения:" in captured.out

    def test_measure_execution_invalid_input(self):
        """Тест обработки ошибок при неверном вводе."""
        with pytest.raises(ValueError):
            measure_execution_time(-10, verbose=False)


class TestEdgeCases:
    """Тесты граничных случаев."""

    def test_boundary_2(self):
        """Тест граничного значения 2."""
        result = sieve_of_eratosthenes(2)
        assert result == [2]

    def test_boundary_3(self):
        """Тест граничного значения 3."""
        result = sieve_of_eratosthenes(3)
        assert result == [2, 3]

    def test_perfect_square(self):
        """Тест с пределом, являющимся полным квадратом."""
        result = sieve_of_eratosthenes(49)  # 7^2
        assert 7 in result
        assert 49 not in result  # 49 = 7 * 7, не простое

    def test_prime_limit(self):
        """Тест когда сам предел - простое число."""
        result = sieve_of_eratosthenes(17)
        assert result[-1] == 17, "Последним должно быть 17"


class TestPerformance:
    """Тесты производительности."""

    def test_performance_10k(self):
        """Тест производительности для 10,000."""
        start = time.perf_counter()
        sieve_of_eratosthenes(10_000)
        duration = time.perf_counter() - start
        assert duration < 0.1, "Выполнение для 10,000 должно занять меньше 0.1 сек"

    def test_performance_100k(self):
        """Тест производительности для 100,000."""
        start = time.perf_counter()
        sieve_of_eratosthenes(100_000)
        duration = time.perf_counter() - start
        assert duration < 1.0, "Выполнение для 100,000 должно занять меньше 1 сек"

    @pytest.mark.slow
    def test_performance_1m(self):
        """Тест производительности для 1,000,000 (медленный тест)."""
        start = time.perf_counter()
        result = sieve_of_eratosthenes(1_000_000)
        duration = time.perf_counter() - start
        assert len(result) == 78498, "До 1,000,000 должно быть 78,498 простых чисел"
        assert duration < 5.0, "Выполнение для 1,000,000 должно занять меньше 5 сек"


class TestCorrectness:
    """Тесты корректности результатов."""

    def test_first_10_primes(self):
        """Тест первых 10 простых чисел."""
        result = sieve_of_eratosthenes(29)
        first_10 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        assert result == first_10

    def test_twin_primes(self):
        """Тест пар простых чисел-близнецов."""
        result = sieve_of_eratosthenes(20)
        # Пары простых чисел, различающихся на 2
        assert 3 in result and 5 in result
        assert 5 in result and 7 in result
        assert 11 in result and 13 in result
        assert 17 in result and 19 in result

    def test_mersenne_primes(self):
        """Тест простых чисел Мерсенна (2^p - 1)."""
        result = sieve_of_eratosthenes(127)
        mersenne_primes = [3, 7, 31, 127]  # 2^2-1, 2^3-1, 2^5-1, 2^7-1
        for mp in mersenne_primes:
            assert mp in result, f"Простое число Мерсенна {mp} должно быть в результате"
