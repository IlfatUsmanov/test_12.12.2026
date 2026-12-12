class Photo:
	def __init__(self, photo_id, size):
		if type(size) is not int or size <= 0:
			raise ValueError("Размер фотографии должен быть положительным целым числом.")
		self.size = size
		self.photo_id = photo_id


class MemoryCard:
	def __init__(self, capacity):
		if type(capacity) is not int or capacity <= 0:
			raise ValueError("Вместимость карты памяти должно быть положительным целым числом.")
		self._capacity = capacity
		self.photos = {}
		self._used_space = 0

	@property
	def capacity(self):
		return self._capacity

	@property
	def used_space(self):
		return self._used_space

	def save(self, photo):
		if photo.photo_id in self.photos:
			raise ValueError("Фото уже сохранено.")
		self.photos[photo.photo_id] = photo

		if self._used_space + photo.size > self._capacity:
			raise ValueError("Превышена память.")
		self._used_space += photo.size

	def delete(self, photo_id):
		if photo_id not in self.photos:
			raise ValueError("Фотографии нет в памяти.")
		self._used_space -= self.photos.get(photo_id).size
		return self.photos.pop(photo_id)


class Camera:
	def __init__(self, capacity):
		self.card = MemoryCard(capacity)

	def store(self, photo):
		self.card.save(photo)

	def erase(self, photo_id):
		return self.card.delete(photo_id)


camera = Camera(15)
first_photo = Photo("F1", 8)
second_photo = Photo("F2", 5)

camera.store(first_photo)
print("Вместимость:", camera.card.used_space, "\n")


camera.store(second_photo)
print("Вместимость:", camera.card.used_space, "\n")

photo = camera.erase("F1")

print("Класс:", type(photo), "\n")

print("Вместимость:", camera.card.used_space, "\n")

print(photo is first_photo)
print(photo is second_photo, "\n")

try:
	camera.erase("F3")
except Exception as error:
	print("Ошибка:", error)