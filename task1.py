class DisplayLight:
	def __init__(self, brightness):
		if not(0 <= brightness <= 100) or type(brightness) is not int:
			raise ValueError("Яркость должна быть целым числом от 0 до 100.")
		self.brightness = brightness

	def adjust(self, delta):
		if type(delta) is not int:
			raise ValueError("Изменение яркости должно быть целым числом.")
		if self.brightness + delta < 0:
			raise ValueError("Яркость не может быть отрицательным числом.")
		if self.brightness + delta > 100:
			raise ValueError("Яркость не может быть превышать 100.")
		self.brightness = self.brightness + delta


light = DisplayLight(90)
light.adjust(10)

print(light.brightness, "\n")

try:
	light.adjust(-101)
except Exception as error:
	print(error)

try:
	light.adjust(1)
except Exception as error:
	print(error)