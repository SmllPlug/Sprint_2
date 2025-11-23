class Movies:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

class Comedy(Movies):
    # Переопределяем метод add_movie
    def add_movie(self, movie):
        # Вызываем метод родительского класса
        super().add_movie(movie)
        return f"Комедии: '{self.movies}'"
    
class Drama(Movies):
    # Переопределяем метод add_movie
    def add_movie(self, movie):
        # Вызываем метод родительского класса
        super().add_movie(movie)
        return f"Драмы: '{self.movies}'"
    
comedy = Comedy()
drama = Drama()
print(comedy.add_movie("Большой куш"))
print(drama.add_movie("Оружейный барон"))