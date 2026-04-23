from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.capabilities import HealCapability, TransformCapability


class InvalidStrategy(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> list[str]:
        return [creature.attack()]

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, Creature):
            return True
        return False


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> list[str]:
        if isinstance(creature, TransformCapability):
            res = []
            res.append(creature.transform())
            res.append(creature.attack())
            res.append(creature.revert())
            return res
        else:
            raise InvalidStrategy(f"Invalid Creature '{creature._name}' "
                                  "for this aggressive strategy")

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        return False


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> list[str]:
        if isinstance(creature, HealCapability):
            res = []
            res.append(creature.attack())
            res.append(creature.heal())
            return res
        else:
            raise InvalidStrategy(f"Invalid Creature '{creature._name}' "
                                  "for this defensive strategy")

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, HealCapability):
            return True
        return False
