from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factory import CreatureFactory


def test_factory(fact: CreatureFactory) -> None:
    base = fact.create_base()
    evolved = fact.create_evolved()

    print(base.describe())
    print(base.attack())

    print(evolved.describe())
    print(evolved.attack())


def test_battle(fact1: CreatureFactory, fact2: CreatureFactory) -> None:
    creature1 = fact1.create_base()
    creature2 = fact2.create_base()

    print(creature1.describe())
    print(" vs.")
    print(creature2.describe())
    print(" fight!")
    print(creature1.attack())
    print(creature2.attack())


if __name__ == '__main__':
    print("Testing factory")
    test_factory(FlameFactory())

    print("\nTesting factory")
    test_factory(TransformCreatureFactory())

    print("\nTesting battle")
    test_battle(FlameFactory(), TransformCreatureFactory())
