

def proverb(*items, qualifier):
    verses_number = len(items)
    if not verses_number:
        return []
    final_verse_item = items[0]
    if qualifier:
        final_verse_item = qualifier + " " + items[0]
    proverb_lines = [f"For want of a {items[number - 1]} the {items[number]} was lost." for number in range(1, verses_number)]
    proverb_lines.append(f"And all for the want of a {final_verse_item}.")
    return proverb_lines
