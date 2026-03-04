from entities.enemies.enemy_straight import EnemyStraight


class EnemyFactory:

    @staticmethod
    def create(enemy_type, x, y):

        if enemy_type == "straight":
            return EnemyStraight(x, y)

        raise ValueError("Unknown enemy type")