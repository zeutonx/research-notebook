"""Synthetic four-gene structural equation model; no biological calibration."""
import argparse

GENES = "ABCD"
W = ((0., 0., 0., 0.), (.55, 0., 0., 0.),
     (-.35, .40, 0., 0.), (0., .30, .50, 0.))


def predict(gene: str, dose: float) -> dict[str, float]:
    """Clamp gene's expression change to dose; propagate downstream."""
    if gene not in tuple(GENES):
        raise ValueError("gene must be A, B, C or D")
    if not -1 <= dose <= 1:
        raise ValueError("dose must be between -1 and 1")
    k = GENES.index(gene)
    delta = [0.] * len(GENES)
    for i, row in enumerate(W):
        delta[i] = dose if i == k else sum(w * d for w, d in zip(row, delta))
    return {g: 1 + d for g, d in zip(GENES, delta)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gene', choices=list(GENES), default='A')
    parser.add_argument('--dose', type=float, default=-1)
    args = parser.parse_args()
    try:
        result = predict(args.gene, args.dose)
    except ValueError as exc:
        parser.error(str(exc))
    print('Synthetic predicted expression (control = 1)')
    for gene, level in result.items():
        print(f'{gene}: {level:.4f}')


if __name__ == '__main__':
    main()
