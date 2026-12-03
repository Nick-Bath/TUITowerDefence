

class Player:
	"""Player Class"""
	DEFAULT_HP = 50
	DEFAULT_SPRITE = "[]"
	DEFAULT_MONEY = 100
	HORIZONTAL_CURSOR_SPEED = 2
	VERTICAL_CURSOR_SPEED = 1
	def __init__(self, position):
		self.__hp = self.DEFAULT_HP
		self.__sprite = self.DEFAULT_SPRITE
		self.__position = position
		self.__money = self.DEFAULT_MONEY

	@property
	def sprite(self):
		return self.__sprite

	@property
	def position(self):
		return self.__position

	@property
	def hp(self):
		return self.__hp

	@property
	def money(self):
		return self.__money

	def spend_money(self, cost):
		self.__money -= cost

	def earn_money(self, bounty):
		self.__money += bounty
		
	def take_damage(self):
		self.__hp -= 10

	def move(self, direction, system, WINDOW_MIN_SIZE):
		if (self.position[0] + direction[0] * self.VERTICAL_CURSOR_SPEED < (system.max_positions[0] - WINDOW_MIN_SIZE[0]) // 2 + 1 or
			self.position[1] + direction[1] * self.HORIZONTAL_CURSOR_SPEED< (system.max_positions[1] - WINDOW_MIN_SIZE[1]) // 2 or
			self.position[0] + direction[0] * self.VERTICAL_CURSOR_SPEED > (system.max_positions[0] + WINDOW_MIN_SIZE[0]) // 2 - 1 or
			self.position[1] + direction[1] * self.HORIZONTAL_CURSOR_SPEED > (system.max_positions[1] + WINDOW_MIN_SIZE[1]) // 2 - 2):
			return
		self.__position = (self.__position[0] + direction[0] * self.VERTICAL_CURSOR_SPEED, self.__position[1] + direction[1] * self.HORIZONTAL_CURSOR_SPEED)