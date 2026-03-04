from world.tile import Tile


class MapLoader:

    @staticmethod
    def load_map(path):

        grid = []
        player_spawn = (0, 0)
        enemy_spawns = []

        with open(path, "r") as f:
            lines = [line.rstrip("\n") for line in f]

        for y, line in enumerate(lines):

            row = []

            for x, char in enumerate(line):

                if char == "#":
                    row.append(Tile(Tile.WALL))

                elif char == "P":
                    player_spawn = (x, y)
                    row.append(Tile(Tile.EMPTY))

                elif char == "E":
                    enemy_spawns.append((x, y))
                    row.append(Tile(Tile.EMPTY))

                else:
                    row.append(Tile(Tile.EMPTY))

            grid.append(row)

        return grid, player_spawn, enemy_spawns