class PrintJob:
	def __init__(self, minutes):
		if minutes <= 0 or type(minutes) is not int:
			raise ValueError("Время должно быть положительным целым числом.")
		self.minutes = minutes

	def duration(self):
		return self.minutes


class BoundJob(PrintJob):
	def __init__(self, minutes, binding_minutes):
		super().__init__(minutes)
		if binding_minutes <= 0 or type(binding_minutes) is not int:
			raise ValueError("Время переплёта должно быть положительным целым числом.")
		self.binding_minutes = binding_minutes

	def duration(self):
		return self.minutes + self.binding_minutes


class BatchJob(PrintJob):
	def __init__(self, minutes, copies):
		super().__init__(minutes)
		if copies <= 0 or type(copies) is not int:
			raise ValueError("Время создания копий должно быть целым положительным числом.")
		self.copies = copies

	def duration(self):
		return self.minutes * self.copies


class PrintQueue:
	def __init__(self):
		self.objects = []

	def add(self, object):
		self.objects.append(object)

	def durations(self):
		return [object.duration() for object in self.objects]


queue = PrintQueue()
queue.add(PrintJob(20))
queue.add(BoundJob(10, 4))
queue.add(BatchJob(6, 3))

print(PrintJob(20).duration())
print(BoundJob(10, 4).duration())
print(BatchJob(6, 3).duration(), "\n")

print(queue.durations())