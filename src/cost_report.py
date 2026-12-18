""" Algorithm 5: cost report """


ASCII_BITS = 8
NOT_WORTH_IT_TEXT = "ABCDE"

def code_width(d):
    width = 1
    room = 2
    steps = 0
    while room < d:
        room *= 2
        width += 1
        steps += 1
    return width, steps


def cost_report(pairs, codes):
    d = len(pairs)
    n = 0
    huffman_message = 0
    code_bits = 0
    steps = 0

    for letter, count in pairs:
        n += count
        huffman_message += count * len(codes[letter])
        code_bits += len(codes[letter])
        steps += 3

    width, width_steps = code_width(d)
    steps += width_steps

    rows = [
        # name, message, table
        ("ASCII", n * ASCII_BITS, 0),
        ("Fixed", n * width, d * (ASCII_BITS + width)),
        ("Huffman", huffman_message, d * ASCII_BITS + code_bits),
    ]
    methods = []
    for name, message, table in rows:
        methods.append({
            "name": name,
            "message": message,
            "table": table,
            "total": message + table,
        })

    report = {"n": n, "d": d, "width": width, "methods": methods}
    return report, steps


def cheapest(report):
    best = report["methods"][0]
    for method in report["methods"]:
        if method["total"] < best["total"]:
            best = method
    return best


def huffman_worth_it(report):
    """Huffman is worth it only if message + table is smaller than BOTH
    ASCII and the fixed-size code (a tie is not worth the extra work)."""
    ascii_row, fixed_row, huffman_row = report["methods"]
    return huffman_row["total"] < min(ascii_row["total"], fixed_row["total"])


def savings(report):
    """Bits Huffman saves against ASCII and against the fixed-size code,
    without and with the table. A negative number means Huffman costs more."""
    ascii_row, fixed_row, huffman_row = report["methods"]
    result = []
    for base in (ascii_row, fixed_row):
        saved_message = base["message"] - huffman_row["message"]
        saved_total = base["total"] - huffman_row["total"]
        percent = 100.0 * saved_total / base["total"] if base["total"] > 0 else 0.0
        result.append({
            "against": base["name"],
            "message": saved_message,
            "total": saved_total,
            "percent": percent,
        })
    return result


def _saving_text(bits):
    if bits >= 0:
        return f"saves {bits} bits"
    return f"costs {-bits} MORE bits"


def print_cost_report(report):
    print(f"n = {report['n']} letters, d = {report['d']} different, "
          f"fixed code = {report['width']} bit(s) per letter")
    print(f"{'Method':<10}{'No table':>10}{'Table':>8}{'With table':>12}")
    for m in report["methods"]:
        print(f"{m['name']:<10}{m['message']:>10}{m['table']:>8}{m['total']:>12}")

    print()
    for row in savings(report):
        print(f"Huffman vs {row['against']:<6}: without table {_saving_text(row['message'])}; "
              f"with table {_saving_text(row['total'])} ({row['percent']:.1f}%)")

    best = cheapest(report)
    print("Cheapest with the table:", best["name"], f"({best['total']} bits)")
    if report["n"] > 0 and not huffman_worth_it(report):
        huffman_total = report["methods"][2]["total"]
        if best["total"] < huffman_total:
            print(f"Huffman is NOT worth it here: {best['name']} ({best['total']} bits) "
                  f"beats Huffman ({huffman_total} bits) once the table is counted.")
        else:
            print(f"Huffman is NOT worth it here: {best['name']} ties with Huffman "
                  f"({huffman_total} bits), so Huffman buys nothing.")
