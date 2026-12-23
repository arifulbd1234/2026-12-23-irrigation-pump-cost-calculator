# Day 78 - 2026-12-23
# Irrigation Pump Cost Calculator
# Practical everyday tool: sech pump (diesel ba electric) kotokhon
# chalale koto tel/bidyut khoroch hobe, ar proti bigha jomite sech
# dite koto taka lagbe seta hisab kore dey - boro mousume sech er
# khoroch age theke jante kaje lage. Pump er khoroch er har
# (litre/ghonta ba unit/ghonta) nijer pump onujayi dite hobe.

import argparse


def irrigation_cost(hours, rate_per_hour, price_per_unit, land_bigha=None):
    """Mot khoroch ar (jomir poriman dile) proti bigha khoroch dey.

    hours: pump kotokhon cholbe
    rate_per_hour: proti ghontay koto litre tel ba koto unit bidyut
    price_per_unit: proti litre/unit er dam taka te
    land_bigha: koto bigha jomite sech hobe (optional)
    """
    if hours <= 0:
        raise ValueError("somoy 0 er beshi hote hobe")
    if rate_per_hour <= 0:
        raise ValueError("proti ghontar khoroch 0 er beshi hote hobe")
    if price_per_unit < 0:
        raise ValueError("dam negative hote parbe na")
    if land_bigha is not None and land_bigha <= 0:
        raise ValueError("jomir poriman 0 er beshi hote hobe")

    total_units = hours * rate_per_hour
    total_cost = total_units * price_per_unit
    result = {
        "total_units": round(total_units, 2),
        "total_cost": round(total_cost, 2),
        "cost_per_hour": round(total_cost / hours, 2),
    }
    if land_bigha is not None:
        result["cost_per_bigha"] = round(total_cost / land_bigha, 2)
        result["hours_per_bigha"] = round(hours / land_bigha, 2)
    return result


def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Sothik sonkhya din.")


def main():
    parser = argparse.ArgumentParser(
        description="Irrigation Pump Cost Calculator"
    )
    parser.add_argument("--test", action="store_true", help="run tests")
    args = parser.parse_args()
    if args.test:
        run_tests()
        return

    print("Sech Pump Khoroch Calculator")
    hours = ask_float("Pump kotokhon cholbe (ghonta): ")
    rate = ask_float("Proti ghontay tel (litre) ba bidyut (unit): ")
    price = ask_float("Proti litre/unit er dam (taka): ")
    land_text = input("Koto bigha jomi (na janle faka rekhe Enter): ").strip()
    land = float(land_text) if land_text else None

    result = irrigation_cost(hours, rate, price, land)
    print(f"\nMot tel/bidyut lagbe: {result['total_units']}")
    print(f"Mot khoroch: {result['total_cost']} taka")
    print(f"Proti ghontay khoroch: {result['cost_per_hour']} taka")
    if land is not None:
        print(f"Proti bighay khoroch: {result['cost_per_bigha']} taka")
        print(f"Proti bighay somoy: {result['hours_per_bigha']} ghonta")


def run_tests():
    # Diesel pump: 5 ghonta, 1.2 litre/ghonta, 105 taka/litre, 2 bigha
    r = irrigation_cost(5, 1.2, 105, 2)
    assert r["total_units"] == 6.0, r
    assert r["total_cost"] == 630.0, r
    assert r["cost_per_hour"] == 126.0, r
    assert r["cost_per_bigha"] == 315.0, r
    assert r["hours_per_bigha"] == 2.5, r

    # Electric pump, jomir poriman chara
    r = irrigation_cost(4, 2.5, 12)
    assert r["total_units"] == 10.0, r
    assert r["total_cost"] == 120.0, r
    assert "cost_per_bigha" not in r, r

    # Bhul input e error
    for bad in [(0, 1, 100), (5, 0, 100), (5, 1, -10)]:
        try:
            irrigation_cost(*bad)
            raise AssertionError(f"error asha korechilam: {bad}")
        except ValueError:
            pass
    try:
        irrigation_cost(5, 1, 100, 0)
        raise AssertionError("jomi 0 hole error asha korechilam")
    except ValueError:
        pass

    print("Sob test pass koreche.")


if __name__ == "__main__":
    main()
