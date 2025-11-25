from pyqpanda3.core import *
from datetime import datetime
import random
import math

#Функции для генерации рандомных углов тета и фи
def getRandomTheta():
    return random.uniform(0, 180)

def getRandomPhi():
    return random.uniform(0, 360)

#Создание массива приватных кубитов с рандомными углами
def generateRandomPrivateQbits(numberOfQbitsInToken):
    resultArray = []
    for i in range(numberOfQbitsInToken):
        privateQbit = PrivateQbit(i+1, getRandomTheta(), getRandomPhi())
        resultArray.append(privateQbit)
    return resultArray

#Создание массива публичных кубитов на основе приватных
def makePublicQbitsArray(privateQbitsArray):
    publicQbitsArray = []
    for privateQbit in privateQbitsArray:
        publicQbitsArray.append(privateQbit.publicQbit)
    return publicQbitsArray

#Сделать спин/задать суперпозицию на всех кубитах в токене
def makeSpinForAllQbitsInToken(token, privateQbits):
    for publicQbit in token.arrayOfPublicQbits:
        privateQbit = findPrivateQbitById(privateQbits, publicQbit.id)
        publicQbit.makeSpin(privateQbit.theta, privateQbit.phi)

#Функция обратного спина для проверки токена
def reverseQbitsInToken(token, privateQbits):
    for publicQbit in token.arrayOfPublicQbits:
        privateQbit = findPrivateQbitById(privateQbits, publicQbit.id)
        publicQbit.makeReverseSpin(privateQbit.theta, privateQbit.phi)

#Функция для поиска приватного кубита в массиве по его айди(используется чтобы публичный кубит нашел свой приватный во время проверки токена)
def findPrivateQbitById(privateQbits, id):
    for el in privateQbits:
        if el.id == id:
            return el
    print("Кубит с таким айди не найден")
    return None

#Функция для измерения состояния кубита
def measureQbit(simulator, qbit, numberOfMeasuresOfSingleQbit):
    programm = QProg() << qbit.circuit << measure(qbit.id, 0)    #qbit.id)
    simulator.run(programm, numberOfMeasuresOfSingleQbit)
    result = simulator.result().get_counts()
    #print("Кубит с id "+str(qbit.id))
    #print(result)
    ones = result.get('1', 0)
    #print("Количество единиц:", ones)
    return result

#Функция для измерения состояний кубитов токена
def measureToken(simulator, token, numberOfMeasuresOfSingleQbit, permissibleNumberOfones):
    if((datetime.now() - token.timeOfCreation).total_seconds() > token.ttl):
        return False
    success = True
    for qbit in token.arrayOfPublicQbits: 
        programm = QProg() << qbit.circuit << measure(qbit.id, 0)    #qbit.id)
        simulator.run(programm, numberOfMeasuresOfSingleQbit)
        result = simulator.result().get_counts()
        #print("Кубит с id "+str(qbit.id))
        #print(result)
        ones = result.get('1', 0)
        #print("Количество единиц:", ones)
        if ones > permissibleNumberOfones:
            success = False
    return success


#Класс, содержащий только суперпозицию. Набор объектов данного класса будут составлять токен
class PublicQbit:
    def __init__(self, id, tag=None):
        self.id = id
        self.tag = tag
        self.circuit = QCircuit()

    def makeSpin(self, theta, phi):   
        self.circuit << RY(self.id, math.radians(theta)) # θ влияет на P(0)/P(1) в Z
        self.circuit << RZ(self.id, math.radians(phi))   # φ задаёт фазу, в Z не видно
        print("Выполнен спин на публичном кубите с id: "+str(self.id))

    def makeReverseSpin(self, theta, phi):
        self.circuit << RZ(self.id, math.radians(-phi))   # φ задаёт фазу, в Z не видно
        self.circuit << RY(self.id, math.radians(-theta)) # θ влияет на P(0)/P(1) в Z
        print("Выполнен обратный спин на публичном кубите с id: "+str(self.id))
        


#Приватный токен - класс, который содержит "инструкцию", как приготовить кубит. 
class PrivateQbit:
    def __init__(self, id, theta, phi, tag=None): #Углы передаются в градусах
        self.id = id
        self.theta = theta
        self.phi = phi
        self.tag = tag
        self.circuit = QCircuit() 
        self.publicQbit = PublicQbit(self.id)

#Класс, описывающий токен
class Token:
    def __init__(self, id, arrayOfPublicQbits, tag=None):
        self.timeOfCreation = datetime.now()
        self.ttl = 5
        self.id = id
        self.arrayOfPublicQbits = arrayOfPublicQbits
        self.tag = tag

    def addQbit(self, publicQbit):
        self.arrayOfPublicQbits.append(publicQbit) 