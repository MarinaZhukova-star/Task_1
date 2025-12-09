from praktikum.database import Database


class TestDatabase:
    def test_available_buns(self):
        database = Database()
        assert len(database.buns) == 3

    def test_available_ingredients(self):
        database = Database()
        assert len(database.ingredients) == 6