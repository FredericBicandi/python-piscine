from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class for a character."""

    def __init__(self, first_name, is_alive=True):
        """Create a character with a name and health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Change the character's health state to dead."""
        pass


class Stark(Character):
    """Stark family character."""

    def __init__(self, first_name, is_alive=True):
        """Create a Stark with a name and health state."""
        super().__init__(first_name, is_alive)

    def die(self):
        """Set is_alive to False."""
        self.is_alive = False
