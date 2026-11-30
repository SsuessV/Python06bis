from ex3 import TransformCreatureFactory
from ex3.creature import Shiftling, Morphagon

if __name__ == '__main__':
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()

    base: Shiftling = factory.create_base()
    evolved: Morphagon = factory.create_evolved()

    print(" base:")
    print(base.describe())
    print(base.attack())
    base.transform()
    print(base.attack())
    base.revert()

    print(" evolved:")
    print(evolved.describe())
    print(evolved.attack())
    evolved.transform()
    print(evolved.attack())
    evolved.revert()
