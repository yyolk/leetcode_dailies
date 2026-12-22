import importlib.util
from pathlib import Path


def _load_cashier():
    # tests/2026/11/test_*.py -> parents[0]=11, [1]=2026, [2]=tests, [3]=repo root
    root = Path(__file__).resolve().parents[3]
    path = root / "solutions" / "2026" / "202611" / "20261130.py"
    spec = importlib.util.spec_from_file_location("daily_20261130", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Cashier


def test_apply_discount_every_n_orders_example():
    Cashier = _load_cashier()
    cashier = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])

    # 1st customer, no discount: 1*100 + 2*200 = 500
    assert cashier.getBill([1, 2], [1, 2]) == 500.0

    # 2nd customer, no discount: 10*300 + 10*100 = 4000
    assert cashier.getBill([3, 7], [10, 10]) == 4000.0

    # 3rd customer, 50% discount: original 1600 * 0.5 = 800
    assert cashier.getBill([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]) == 800.0

    # 4th customer, no discount
    assert cashier.getBill([4], [10]) == 4000.0

    # 5th customer, no discount
    assert cashier.getBill([7, 3], [10, 10]) == 4000.0

    # 6th customer, 50% discount: 14700 * 0.5 = 7350
    assert cashier.getBill([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]) == 7350.0

    # 7th customer, no discount: 5*200 + 3*300 + 2*300 = 1000 + 900 + 600 = 2500
    assert cashier.getBill([2, 3, 5], [5, 3, 2]) == 2500.0
