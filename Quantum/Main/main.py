from pyqpanda3.core import *
from QbitUtils import *
import time

simulator = CPUQVM() #Содание пустого квантового симулятора на CPU
numberOfQbitsInToken = 10 #Количество кубитов в токене
numberOfMeasuresOfSingleQbit = 10000 #Количество измерений одного кубита
permissibleNumberOfones = 50   #Допустимое количество единиц при проверке токена

#Создаем приватные кубиты
privateQbitsArray = generateRandomPrivateQbits(numberOfQbitsInToken)
print("Приватные кубиты:")
for el in privateQbitsArray:
    print("___________")
    print("Кубит №", str(el.id))
    print("  Тета:", str(el.theta))
    print("  Фи:", str(el.phi))
    print("  Id дочернего публичного кубита:", str(el.publicQbit.id))
    print(measureQbit(simulator, el, numberOfMeasuresOfSingleQbit))
    print("___________")
print("")


#Создаем массив публичных кубитов на основе приватных
publicQbitsArray = makePublicQbitsArray(privateQbitsArray)
print("\nПубличные кубиты:")
for el in publicQbitsArray:
    print("___________")
    print("Кубит №", str(el.id))
    print(measureQbit(simulator, el, numberOfMeasuresOfSingleQbit))
    print("___________")
print("")

#Создаем токен на основе публичных кубитов
token = Token(1, publicQbitsArray)

#Делаем спины на всех кубитах
makeSpinForAllQbitsInToken(token, privateQbitsArray)
print("\n")

print("Публичные кубиты внутри токена после спина:")
for el in token.arrayOfPublicQbits:
    print("___________")
    print("Кубит №", str(el.id))
    print(measureQbit(simulator, el, numberOfMeasuresOfSingleQbit))
    print("___________")
print("")

time.sleep(4)

#Имитируем проверку



#Разворачиваем все кубиты в токене
reverseQbitsInToken(token, privateQbitsArray)

print("Публичные кубиты внутри токена после обратного спина:")
for el in token.arrayOfPublicQbits:
    print("___________")
    print("Кубит №", str(el.id))
    print(measureQbit(simulator, el, numberOfMeasuresOfSingleQbit))
    print("___________")
print("")


#Замеряем все кубиты в нашем токене(для наглядности)
resultOfTokenMeasure = measureToken(simulator, token, numberOfMeasuresOfSingleQbit, permissibleNumberOfones)
print("Результат проверки: "+str(resultOfTokenMeasure))

