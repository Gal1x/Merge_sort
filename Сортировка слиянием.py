def merge_sort(arr):
    # Если массив пустой или из одного элемента, возвращаем его
    if len(arr) <= 1:
        return arr
    
    # Делим массив пополам
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    
    # Сливаем две отсортированные половины
    return merge(left_half, right_half)

def merge(left, right):
    result = []
    left_index = 0
    right_index = 0
    
    # Сравниваем элементы из обеих половин и добавляем меньший
    while left_index < len(left) and right_index < len(right):
        if left[left_index] < right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1
    
    # Добавляем оставшиеся элементы из левой половины
    while left_index < len(left):
        result.append(left[left_index])
        left_index += 1
        
    # Добавляем оставшиеся элементы из правой половины
    while right_index < len(right):
        result.append(right[right_index])
        right_index += 1
    
    return result

# Ввод данных от пользователя
print("Введите числа через пробел:")
user_input = input().strip()

# Проверка на пустой ввод
if not user_input:
    print("Вы не ввели числа")
else:
    try:
        # Преобразуем строку в список чисел
        numbers = list(map(int, user_input.split()))
        
        print("\nИсходный массив:", numbers)
        print("Сортируем...")
        
        # Вызываем функцию сортировки
        sorted_numbers = merge_sort(numbers)
        
        print("Отсортированный массив:", sorted_numbers)
        
    except ValueError:
        print("Ошибка! Вводите только числа, разделенные пробелами.")