class Tile:
    """
    Represents a single tile on the grid.
    """

    EMPTY = 0
    WALL = 1

    def __init__(self, tile_type):
        self.type = tile_type

    @property
    def is_blocking(self):
        return self.type == Tile.WALL