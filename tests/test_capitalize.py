from capitalize import capitalize
if capitalize('hello') != 'Hello':
    raise Exception("Функция capitalize не работает корректно")
if capitalize('') != '':
    raise Exception("Функция capitalize не работает корректно")
print("Все тесты пройдены!")

