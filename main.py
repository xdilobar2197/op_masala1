# op_masala1


class Avtomobil:
    def __init__(self, model, rang, yil, narx):
        self.model = model
        self.rang = rang
        self.yil = yil
        self.narx = narx

    def get_age(self, current_year):
        return current_year - self.yil

    def get_info(self):
        return f"Model: {self.model}, Rang: {self.rang}, Yil: {self.yil}, Narx: {self.narx}"



car1 = Avtomobil("Chevrolet Malibu", "Qora", 2020, 25000)

print(car1.get_info())
print(car1.get_age(2025))
