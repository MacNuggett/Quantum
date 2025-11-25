from pyqpanda3.core import *

qvm = CPUQVM()

c = QCircuit()
c << H(0)        # суперпозиция на кубите 0
c << CNOT(0,1)   # «приклеиваем» 1-й к 0-му

p = QProg()
p << c
p << measure(0,0) << measure(1,1)

qvm.run(p, 4000)
print(qvm.result().get_counts())  # ждём в основном '00' и '11'
