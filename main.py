#11-m
class City:
    def __init__(self, name, population):
        self.name = name
        self.__population = population
        
    def get_population(self):
        return self.__population
    
    def set_population(self, new_population):
        self.__population = new_population
        
c1 = City("Mystic Falls", 44)

print(c1.name)
print(c1.get_population())

c1.set_population(3021)
print(c1.get_population())
