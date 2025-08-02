class GroupLimitError(Exception):
    def __init__(self, message="Group cannot have more than 10 students"):
        self.message = message
        super().__init__(self.message)
