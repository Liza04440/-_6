my_dict = {'Max': 2001, 'Olga': 2000, 'Sasha': 2002}
print(my_dict)
print(my_dict.get('Max')) #Безопасно проверяем и выводим знаечние ключа, если есть
print(my_dict.get('Oleg'))
my_dict.update({'Misha': 1999, 'Karina': 1998}) #Добавляем еще 2 пары
print(my_dict)
a = my_dict.pop('Max')
print(a)
print(my_dict)
print()
#Работа с множествами
my_set = {1, 2, 3, 3, 3, 2, 5, 'string', 'string'}
print(my_set)
my_set.add(4)
my_set.add('string_2')
print(my_set)
my_set.remove(1)
print(my_set)
