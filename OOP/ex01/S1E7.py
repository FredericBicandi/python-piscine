from S1E9 import Character


class Baratheon(Character):
    # your code here
    def __init__(self, first_name, is_alive=True):
        """Represent a Baratheon character with a name and health state."""

        super().__init__(first_name, is_alive)
        self.first_name = "Baratheon"
        self.is_alive = is_alive
        self.eyes = "brown"
        self.hair = "dark"

    def die(self):
        """Set is_alive to False."""
        self.is_alive = False

class Lannister(Character):
    """Represent a Lannister character with a name and health state."""

    def __init__(self, first_name, is_alive=True):
        """Create a Lannister with a name and health state."""

        super().__init__(first_name, is_alive)
        self.first_name = "Lannister"
        self.is_alive = is_alive
        self.eyes = "green"
        self.hair = "blonde"    

    def die(self):
        """Set is_alive to False."""
        self.is_alive = False