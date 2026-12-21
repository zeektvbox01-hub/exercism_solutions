from math import floor

def sum_of_multiples(limit, multiples):
    all_multiples = []
    for multiple in multiples:
        if multiple == 0:
            continue
        number_multiples = [number for number in range(multiple, limit, multiple)]
        all_multiples.extend(number_multiples)
    all_multiples = list(set(all_multiples))
    return sum(all_multiples)
        
