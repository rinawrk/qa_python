## Реализованные автотесты

Тесты написаны для класса `BooksCollector`:

### add_new_book
- `test_add_new_book_adds_book_when_name_length_is_valid`  
  Проверка добавления книги с валидной длиной названия (граничные значения): **1 символ** и **40 символов** (параметризация).
- `test_add_new_book_does_not_add_book_when_name_length_is_invalid`  
  Проверка, что книга **не добавляется** при невалидной длине названия: **0 символов** и **41 символ** (параметризация).

### set_book_genre
- `test_set_book_genre_sets_valid_genre_for_existing_book`  
  Для существующей книги устанавливается валидный жанр (пример: "Фантастика").

### get_book_genre
- `test_get_book_genre_returns_genre_for_existing_book_with_genre`  
  Метод возвращает жанр книги, который был установлен ранее.

### get_books_with_specific_genre
- `test_get_books_with_specific_genre_returns_books_with_requested_genre`  
  Смешанный набор (две книги с разными валидными жанрами): метод возвращает **только книги запрошенного жанра**.

### get_books_genre
- `test_get_books_genre_returns_books_with_their_genres`  
  Метод возвращает словарь книг и их жанров в ожидаемом виде (проверяется полный словарь).

### get_books_for_children
- `test_get_books_for_children_returns_only_non_age_rated_books`  
  Из смешанного набора возвращаются только книги, подходящие детям (возрастные жанры отфильтровываются).

### add_book_in_favorites / get_list_of_favorites_books / delete_book_from_favorites
- `test_add_book_in_favorites_does_not_add_duplicate`  
  Книга не добавляется в избранное повторно (в списке избранного одна запись).
- `test_delete_book_from_favorites_removed_book_not_in_list_of_favorites`  
  После удаления книга отсутствует в списке избранного.
- `test_get_list_of_favorites_books_returns_added_favorite_book`  
  Метод возвращает список избранных книг с добавленной книгой.