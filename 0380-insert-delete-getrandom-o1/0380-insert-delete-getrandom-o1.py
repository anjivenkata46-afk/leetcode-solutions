import random


class RandomizedSet:
    def __init__(self):
        self.values: list[int] = []
        self.pos: dict[int, int] = {}

    def insert(self, val: int) -> bool:
        if val in self.pos:
            return False

        self.pos[val] = len(self.values)
        self.values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.pos:
            return False

        idx = self.pos[val]
        last_val = self.values[-1]

        # Move the last element into the removed slot to keep O(1) removal.
        self.values[idx] = last_val
        self.pos[last_val] = idx

        self.values.pop()
        del self.pos[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.values)