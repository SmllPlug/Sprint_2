class PointsForPlace:
    # Инициализируем статический метод для подсчета баллов за место
    @staticmethod
    def get_points_for_place(place):
        # Инициализируем локальную переменную для баллов
        points = 0 
        # Проверяем корректность места
        if place > 100:
            print("Баллы начисляются только первыми 100 участникам")
        elif place < 1:
            print("Спортсмен не может занять нулевое или отрицательное место")
        else:
            points = 101 - place
        return points

class PointsForMeters:
    # Инициализируем статический метод для подчисления баллов за метры
    @staticmethod
    def get_points_for_meters(meters):
        # Инициализируем локальную переменную для баллов
        points = 0
        if meters < 0:
            print("Количество метров не может быть отрицательным")
        else:
            points = meters * 0.5
        return points

class TotalPoints(PointsForPlace, PointsForMeters):
    # Метод для подсчета общих баллов
    def get_total_points(self, meters, place):
        total = self.get_points_for_place(place) + self.get_points_for_meters(meters)

        return total
    
points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10)) 


        

