immutable_var = (1,2,3, True, "string")
print(immutable_var)
# Сам кортеж неизменяем: нельзя заменить, добавить,удалить эелементы
# но мы можем изменить объект внутри кортежа: списки, множества, словари
mutable_list = [1,2,3, True, "string"]
mutable_list.append('modified') # добавили элемент в конец списка
print(mutable_list)