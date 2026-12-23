"""Cow testleri"""
from unittest.mock import patch

from farm.cow import Cow

class TestCow:
    """Cow sınıfının testleri"""

    def test_initialize_sets_energy_to_zero(self):
        """Energy sıfırla başlar"""
        assert Cow().energy == 0

    def test_initialize_sets_milk_to_zero(self):
        """Milk sıfırla başlar"""
        assert Cow().milk == 0

    def test_talk_returns_moo(self):
        """talk moo döndürür"""
        assert Cow().talk() == "moo"

    def test_feed_adds_energy(self):
        """feed energy'yi 1 artırır"""
        cow = Cow()
        cow.feed()
        assert cow.energy == 1

    def test_feed_adds_milk(self):
        """feed 2 litre süt ekler"""
        cow = Cow()
        cow.feed()
        assert cow.milk == 2

    def test_feed_extends_method(self):
        """feed parent metodunu çağırır"""
        with patch("farm.animal.Animal.feed") as parent_feed:
            Cow().feed()
        parent_feed.assert_called_once()
