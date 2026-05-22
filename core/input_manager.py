class InputManager:
    def __init__(self, target_key):
        self.target_key = target_key

    def check_key(self, key):
        return key.upper() == self.target_key.upper()