from pyqpanda3.core import *
from QbitUtils import *

#Создаем пустой квантовый симулятор на CPU
simulator = CPUQVM()
numberOfQbitsInToken = 5
numberOfMeasuresOfSingleQbit = 1000

permissibleNumberOfones = 50   #Допустимое количество единиц при проверке токена

#Создаем приватные кубиты
privateQbitsArray = generateRandomPrivateQbits(numberOfQbitsInToken)


#Создаем массив публичных кубитов на основе приватных
publicQbitsArray = makePublicQbitsArray(privateQbitsArray)


#Создаем токен на основе публичных кубитов
token = Token(1, publicQbitsArray)

#Делаем спины на всех кубитах в токене
makeSpinForAllQbitsInToken(token, privateQbitsArray)

#Имитируем проверку


#Разворачиваем все кубиты в токене
reverseQbitsInToken(token, privateQbitsArray)


#Замеряем все кубиты в нашем токене(для наглядности)
measureToken(simulator, token, numberOfMeasuresOfSingleQbit, permissibleNumberOfones)