def get_charset(chars: str | list[str]):
    charset = set(chars)

    if "?" in chars:
        charset.remove("?")

    return charset


def fewest_instructions(barcode: str):
    chars = get_charset(barcode)
    n = len(chars)

    if n <= 1:
        return 1

    fewest_instructions_found = False

    while not fewest_instructions_found:
        fewest_instructions_found = True

        for i in range(n):
            if len(get_charset(barcode[i::n])) > 1:
                fewest_instructions_found = False
                n += 1
                break

    return n


def solve_a(input_string: str):
    barcodes = input_string.split("\n")
    return sum(fewest_instructions(barcode) for barcode in barcodes)


def solve_b(input_string: str):
    barcode = input_string.replace("\n", "")
    return fewest_instructions(barcode)
