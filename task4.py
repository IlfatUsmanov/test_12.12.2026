class Request:
	def __init__(self, request_id):
		self.request_id = request_id


class Team:
	def __init__(self, team_id):
		self.team_id = team_id


class Dispatcher:
	def __init__(self):
		self.busy_requests = {}
		self.free_requests = {}
		self.teams = {}
		self.selected_requests = {}

	def add_request(self, request):
		if request.request_id in self.free_requests:
			raise ValueError("Заявка уже зарегистрирована.")
		self.free_requests[request.request_id] = request

	def register_team(self, team):
		if team.team_id in self.teams:
			raise ValueError("Команда уже зарегистрирована.")
		self.teams[team.team_id] = team

	def assign(self, request_id, team_id):
		if team_id not in self.teams:
			raise ValueError("Команда не зарегистрирована.")
		if request_id not in self.free_requests:
			raise ValueError("Заявка не зарегистрирована.")
		if bool(self.selected_requests.get(request_id)):
			raise ValueError("Заявка уже назначена.")

		self.selected_requests[request_id] = team_id
		self.busy_requests[request_id] = self.free_requests.pop(request_id)

	def usassign(self, request_id, team_id):
		if team_id not in self.teams:
			raise ValueError("Команда не зарегистрирована.")
		if request_id not in self.busy_requests:
			raise ValueError("Заявка не зарегистрирована.")
		if not(bool(self.selected_requests.get(request_id))):
			raise ValueError("Заявка не назначена ни за кем.")
		if self.selected_requests[request_id] != team_id:
			raise ValueError("Заявка не числится за этой командой.")

		self.selected_requests.pop(request_id)
		self.free_requests[request_id] = self.busy_requests.pop(request_id)

	def usassigned_requests(self):
		return list(self.free_requests.values())

	

desk = Dispatcher()
request = Request("R1")

desk.add_request(request)
desk.register_team(Team("T1"))
desk.register_team(Team("T2"))
desk.assign("R1", "T2")

print(desk.usassigned_requests() == [])
print(desk.usassigned_requests() == [request], "\n")

desk.usassign("R1", "T2")

print(desk.usassigned_requests() == [])
print(desk.usassigned_requests() == [request], "\n")

try:
	desk.usassign("R1", "T1")
except Exception as error:
	print(error)