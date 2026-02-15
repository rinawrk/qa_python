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
        #Act
        collector.add_new_book(name)
        
        #Assert: книга добавилась
        assert name in collector.books_genre


    @pytest.mark.parametrize(
        "name",
        [
            "",         # 0 символов (ниже нижней границы)
            "A" * 41,   # 41 символ (выше верхней границы)
        ],
        ids=["len_0", "len_41"]
    )
    def test_add_new_book_does_not_add_book_when_name_length_is_invalid(self, collector, name):
        #Act
        collector.add_new_book(name)

        #Assert: книга не добавилась
        assert name not in collector.books_genre