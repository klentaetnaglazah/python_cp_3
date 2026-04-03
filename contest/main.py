def array_diff(a: list, b: list) -> list:
    a_clone = a.copy()
    for el in b:
        for sub_el in range(len(a_clone) - 1, -1, -1):
            if a_clone[sub_el] == el:
                del a_clone[sub_el]
    return a_clone

def sum_pairs(nums: list, sum: int) -> list:
    

def remove_duplicate_ids(obj: dict) -> dict:
    """Решение для Задачи 3"""
    pass

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy():
    """Решение для Задачи 4"""
    pass
