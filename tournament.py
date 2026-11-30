from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factory import CreatureFactory
from ex3.creature import Creature
from ex4 import (
    NormalStrategy,
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError
)


def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:

    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    creatures: list[tuple[Creature, BattleStrategy]] = []

    for factory, strategy in opponents:
        creature = factory.create_base()
        creatures.append((creature, strategy))

    try:
        for i in range(len(creatures)):
            for j in range(i + 1, len(creatures)):

                creature1, strategy1 = creatures[i]
                creature2, strategy2 = creatures[j]

                print("\n* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now fight!")

                strategy1.act(creature1)
                strategy2.act(creature2)

    except InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


if __name__ == "__main__":

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")

    opponents = [
        (FlameFactory(), NormalStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ]

    battle(opponents)

    print()

    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")

    opponents = [
        (TransformCreatureFactory(), AggressiveStrategy()),
        (FlameFactory(), AggressiveStrategy())
    ]

    battle(opponents)
