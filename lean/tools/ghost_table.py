"""Emit candidate Lean data. Only the Lean checker establishes correctness."""
import argparse


def multiply(a, b):
    return [sum(a[j] * b[k - j] for j in range(k + 1)) for k in range(len(a))]


def table(word, cutoff):
    """Rows contain the truncated output and each successive cube needed."""
    digits = [1, *word, 0, 0]
    rows = []
    for n, digit in enumerate(digits):
        for row in rows:
            a = row[-1]
            row.append(multiply(multiply(a, a), a))
        # The constant term is the input digit. All positive degrees of the
        # input ghost component come from the Teichmüller perturbation.
        output = [digit]
        for k in range(1, cutoff + 1):
            numerator = int(k == 3**n) - sum(3**i * row[-1][k] for i, row in enumerate(rows))
            coefficient, remainder = divmod(numerator, 3**n)
            if remainder:
                raise ArithmeticError((n, k, numerator))
            output.append(coefficient)
        rows.append([output])
    return rows


def render(word, cutoff):
    name = 'table' + word
    # Keep every constant coefficient in {0, 1, -1} under repeated cubing.
    lifts = [-1 if digit == '2' else int(digit) for digit in word]
    rows = table(lifts, cutoff)
    body = ',\n   '.join('[%s]' % ',\n    '.join(map(str, row)) for row in rows)
    return (f'private def {name} : Table :=\n  [{body}]\n\n'
            f'private theorem {name}_ok : check {lifts} {name} '
            f'{len(rows) - 1} {cutoff} = true := by\n  decide +kernel')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('words', nargs='+', help='ternary digits in increasing index order')
    parser.add_argument('--cutoff', type=int, default=6, help='inclusive degree bound')
    args = parser.parse_args()
    if args.cutoff < 0 or any(set(w) - set('012') for w in args.words):
        parser.error('expected ternary words and a nonnegative cutoff')
    print('\n\n'.join(render(w, args.cutoff) for w in args.words))
