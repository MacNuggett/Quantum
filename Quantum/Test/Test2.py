from pyqpanda3.core import *
from 
import math

#Создаем пустой квантовый симулятор на CPU
simulator = CPUQVM()

#Функция генерации квантовой схемы на основе углов тета и фи
def getCircuitFromDegrees(index, theta, phi):
    circuit = QCircuit()
    circuit << RY(index, math.radians(theta)) # θ влияет на P(0)/P(1) в Z
    circuit << RZ(index, math.radians(phi))   # φ задаёт фазу, в Z не видно
    return circuit

#Функция измерения кубита нужное количество раз
def measureQbit(index, circuit):
    programm = QProg() << circuit << measure(index, index)
    simulator.run(programm, 1000)
    return simulator.result()
    #Потом добавить .get_counts()

degrees = (0, 45, 90, 135, 180)
#Для каждого из углов Тета выше берем кубит и поворачиваем его по сфере Блоха, измеряем + выводим результаты



for i in range(len(degrees)):
    print("Угол " + str(degrees[i]))
    circuit = getCircuitFromDegrees(i, degrees[i], 0)
    result = measureQbit(i, circuit)
    print(result.get_counts())
