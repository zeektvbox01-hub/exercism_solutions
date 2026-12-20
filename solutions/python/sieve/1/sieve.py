def primes(limit):
    list_of_numbers = [number for number in range(2,limit + 1)]
    composite = []
    for number in list_of_numbers:
        if number in composite:
            continue
        multiples = [number * multiplier for multiplier in range(2, (limit // 2) + 1)]
        composite.extend(multiples)
    composite = list(set(composite))
    return [number for number in list_of_numbers if number not in composite]
