import unittest
from experiments.grn import predict


class TestGRN(unittest.TestCase):
    def test_control(self):
        self.assertEqual(predict('A', 0), dict.fromkeys('ABCD', 1.0))

    def test_a_knockout(self):
        for gene, expected in zip('ABCD', [0., .45, 1.13, .90]):
            self.assertAlmostEqual(predict('A', -1)[gene], expected)

    def test_clamp_b(self):
        for gene, expected in zip('ABCD', [1., 0., .60, .50]):
            self.assertAlmostEqual(predict('B', -1)[gene], expected)

    def test_terminal_gene(self):
        self.assertEqual(predict('D', 1), {'A': 1., 'B': 1., 'C': 1., 'D': 2.})

    def test_validation(self):
        for gene, dose in [('AB', 0), ('X', 0), ('A', 2), ('A', float('nan'))]:
            with self.assertRaises(ValueError):
                predict(gene, dose)
