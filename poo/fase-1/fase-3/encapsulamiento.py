#class cuentabancaria:
 #   def __init__(self, titular, saldo):
  #      self.__titular = titular
   #     self.__saldo = saldo
        
#cuenta1 = cuentabancaria("Juan", 300000)
#cuenta1.__saldo = -500000

#print(cuenta1.__saldo)
#print(cuenta1.__dict__)


class cuentabancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo
        
cuenta1 = cuentabancaria("Juan", 90000)
print(cuenta1._cuentabancaria__saldo)
cuenta1.__saldo = -30000
print(cuenta1.__saldo)


#