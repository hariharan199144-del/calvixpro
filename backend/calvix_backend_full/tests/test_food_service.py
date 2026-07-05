from app.services import food_service


class FakeQuery:
    def __init__(self, count):
        self._count = count

    def count(self):
        return self._count


class FakeDB:
    def __init__(self, count=0):
        self._count = count

    def query(self, model):
        return FakeQuery(self._count)


def test_seed_demo_foods_if_empty_creates_sample_records(monkeypatch):
    created = []

    def fake_create_food(db, food):
        created.append(food)
        return food

    monkeypatch.setattr(food_service, "create_food", fake_create_food)

    db = FakeDB(count=0)
    result = food_service.seed_demo_foods_if_empty(db)

    assert len(created) > 0
    assert any(food.name == "Banana" for food in created)
    assert len(result) > 0
