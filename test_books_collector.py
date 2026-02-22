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
        
        # Act
        collector.add_new_book(name)
        
        # Assert: книга добавилась в словарь
        assert name in collector.get_books_genre()


    @pytest.mark.parametrize(
        "name",
        [
            "",         # 0 символов (меньше нижней границы)
            "A" * 41,   # 41 символ (больше верхней границы)
        ],
        ids=["len_0", "len_41"]
    )
    def test_add_new_book_does_not_add_book_when_name_length_is_invalid(self, collector, name):
        
        # Act
        collector.add_new_book(name)

        # Assert: книга не добавилась в словарь
        assert name not in collector.get_books_genre()
    
    
    def test_set_book_genre_sets_valid_genre_for_existing_book(self, collector):
        
        # Arrange
        name = "Хоббит"
        collector.add_new_book(name)

        genre = "Фантастика"

        # Act
        collector.set_book_genre(name, genre)

        # Assert: для книги установлен указанный жанр
        assert collector.get_book_genre(name) == genre


    def test_get_book_genre_returns_genre_for_existing_book_with_genre(self, collector):
        
        # Arrange
        name = "Хоббит"
        genre = "Фантастика"

        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        # Act
        result = collector.get_book_genre(name)

        # Assert: полученный в результате жанр соответсвует жанру книги
        assert result == genre


    def test_get_books_with_specific_genre_returns_books_with_requested_genre(self, collector):
        
        # Arrange: две книги с валидными жанрами - проверка фильтрации одним тестом
        books = [
        ("Хоббит", "Фантастика"),
        ("Шерлок Холмс", "Детективы"),
        ]

        for name, genre in books:
            collector.add_new_book(name)
            collector.set_book_genre(name, genre)

        # Act
        result = collector.get_books_with_specific_genre("Фантастика")

        # Assert: в результате возвращается только книга запрошенного жанра
        assert result == ["Хоббит"]


    def test_get_books_genre_returns_books_with_their_genres(self, collector):
        
        # Arrange
        books = [
        ("Хоббит", "Фантастика"),
        ("Шерлок Холмс", "Детективы"),
        ]

        for name, genre in books:
            collector.add_new_book(name)
            collector.set_book_genre(name, genre)

        # Act
        result = collector.get_books_genre()

        # Assert: в результате возвращается словарь с указанными данными
        assert result == {
            "Хоббит": "Фантастика",
            "Шерлок Холмс": "Детективы",
        }


    def test_get_books_for_children_returns_only_non_age_rated_books(self, collector):
        
        # Arrange: одна подходящая, одна возрастная - проверка фильтрации одним тестом
        books = [
        ("Хоббит", "Фантастика"),        # подходит детям
        ("Шерлок Холмс", "Детективы"),   # возрастной жанр
        ]

        for name, genre in books:
            collector.add_new_book(name)
            collector.set_book_genre(name, genre)

        # Act
        result = collector.get_books_for_children()

        # Assert: в результате возвращается только книга подходящего жанра
        assert result == ["Хоббит"]


    def test_add_book_in_favorites_does_not_add_duplicate(self, collector):
        
        # Arrange
        name = "Хоббит"
        collector.add_new_book(name)

        # Act: добавляем дважды
        collector.add_book_in_favorites(name)
        collector.add_book_in_favorites(name)

        # Assert: книга в избранном встречается один раз
        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 1


    def test_delete_book_from_favorites_book_is_not_in_favorites_list(self, collector):
    
        # Arrange
        name = "Хоббит"
        collector.add_new_book(name)
        collector.add_book_in_favorites(name)

        # Act
        collector.delete_book_from_favorites(name)

        # Assert: удалённой книги нет в списке избранного
        assert name not in collector.get_list_of_favorites_books()


    def test_get_list_of_favorites_books_returns_added_favorite_book(self, collector):
        
        # Arrange
        name = "Хоббит"
        collector.add_new_book(name)
        collector.add_book_in_favorites(name)

        # Act
        favorites = collector.get_list_of_favorites_books()

        # Assert: в результате возвращается добавленная в избранное книга
        assert favorites == [name]
