import pytest
from main import BooksCollector


class TestBooksCollector:

    @pytest.mark.parametrize(
        "name",
        [
            "A",        # 1 символ (нижняя граница)
            "A" * 40,   # 40 символов (верхняя граница)
        ],
        ids=["len_1", "len_40"]
    )
    def test_add_new_book_adds_book_when_name_length_is_valid(self, collector, name):

        collector.add_new_book(name)

        assert name in collector.books_genre   #проверяем, что книга добавилась
