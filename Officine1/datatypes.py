import re

class CodiceFiscale(str):
	def __new__(cls, s)->Self:
		cf_pulito = s.strip().upper()
		if cf_pulito is None or not re.fullmatch('[A-Z]{6}[0-9]{2}[A-Z][0-9]{2}[0-9A-Z]{4}[A-Z]', cf_pulito):
			raise ValueError(f"La stringa {cf_pulito} non è un codice fiscale valido")
		elif cf_pulito == "":
			raise ValueError("Codice Fiscale {cf_pulito} non può essere vuoto")
		return super().__new__(cls, cf_pulito)

class Targa(str):
	def __new__(cls,s)->Self:

		stringa_pulita = s.strip().upper()
		if stringa_pulita is None or not re.fullmatch('[A-HJ-NP-TV-Z]{2}[0-9]{3}[A-HJ-NP-Z]{2}', stringa_pulita):
			raise ValueError(f"La stringa {stringa_pulita} non è una targa valida")
		elif stringa_pulita == "":
			raise ValueError("La stringa {stringa_pulita} non può essere vuota")
		return super().__new__(cls, stringa_pulita)

class Telefono(str):
	def __new__(cls, numero)->Self:
		numero = numero.replace(" ","")
		if numero is None or not re.fullmatch('\+[0-9]{0,15}', numero):
			raise ValueError(f"il numero di telefono {numero} non è un numero di telefono valido")
		elif numero == "":
			raise ValueError("Numero {numero} non può essere vuoto")

		return super().__new__(cls, numero)


class Indirizzo:
	__via:str
	__civico:str
	__cap:str

	def __init__(self, via:str, civico:str, cap:str):
		if via is None or via == "":
			raise ValueError("Via non può essere None")
		else:
			self.__via = via
		if civico is None or not re.fullmatch('[1-9][0-9]{0,3}(?:\\/[0-9A-Za-z]+|[A-Za-z]|BIS|TER|bis|ter)?',civico):
			raise ValueError("Civico {civico} non valido")
		elif civico == "":
			raise ValueError("Civico {civico} non può essere vuoto")
		else:
			self.__civico = civico.upper()

		if cap is None or not re.fullmatch('[0-9]{5}', cap):
			raise ValueError("Cap {cap} non valido")
		elif cap == "":
			raise ValueError("Cap {cap} non può essere vuoto")
		else: 
			self.__cap = cap


	def getVia(self)->str:
		return self.__via

	def getCivico(self)->str:
		return self.__civico

	def getCap(self)->str:
		return self.__cap

	def __hash__(self)->int:
		return hash((self.getVia(), self.getCivico(), self.getCap()))

	def __eq__(self, other:Any)-> bool:
		if other is None or type(o) != type(self) or hash(self) != hash(other):
			return False

		return((self.getVia(), self.getCivico(), self.getCap())==(other.getVia(), other.getCivico(), other.getCap()))

	def __str__(self)->str:
		return f"{self.getVia} {self.getCivico}, {self.getCap}"

	
