def array_diff(a: list, b: list) -> list:
    a_clone = a.copy()
    for el in b:
        for sub_el in range(len(a_clone) - 1, -1, -1):
            if a_clone[sub_el] == el:
                del a_clone[sub_el]
    return a_clone

def sum_pairs(nums: list, sum: int) -> list:
    seen = set()
    for num in nums:
        complement = sum - num
        if complement in seen:
            return [complement, num]
        seen.add(num)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    sorted_keys = sorted(obj.keys(), key=int, reverse=True)
    used_chars = set()
    result = {}
    for key in sorted_keys:
        unique_chars = []
        for char in obj[key]:
            if char not in used_chars and char not in unique_chars:
                unique_chars.append(char)
        result[key] = unique_chars
        used_chars.update(unique_chars)
    return dict(sorted(result.items(), key=lambda x: int(x[0])))

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy(n: int):
    def decorator(func):
        call_count = 0
        def wrapper(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            if n == 1:
                return func(*args, **kwargs)
            elif n == -1:
                return None
            elif n > 0:
                if call_count % n == 1:
                    return func(*args, **kwargs)
                else:
                    return None
            else:
                abs_n = abs(n)
                if call_count % abs_n == 0:
                    return None
                else:
                    return func(*args, **kwargs)
        return wrapper
    return decorator