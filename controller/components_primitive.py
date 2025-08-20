# This file contains a family of objects: 'primitive components'.
# Primitive components have only one single int-type value,
# and upon updating that value they may return a simple Event object.
# 'Primitive' does NOT mean they have to work in a simple way!


from abc import ABC, abstractmethod
try:
    from event import Event
except ImportError:
    from .event import Event


class Component(ABC):
    def __init__(self, name: str) -> None:
        self.name = name
        self.disabled = False


class ComponentPrimitive(Component, ABC):
    @abstractmethod
    def __init__(self, name: str, initial_value: int) -> None:
        super().__init__(name)
        self._value = initial_value

    def get_value(self) -> int:
        return self._value

    def update_value(self, new_value: int) -> Event | None:
        if self.disabled:
            return None
        assert new_value in self._new_value_allowed_set()
        if new_value == self._value:
            return None
        old_value = self._value
        self._value = new_value
        return self._changed_value_event(old_value, new_value)

    @abstractmethod
    def _new_value_allowed_set(self) -> tuple[int, ...]:
        ...

    def _changed_value_event(self, old_value, new_value) -> Event:
        return Event(event_type="primitive_value_change", class_name = self.__class__.__name__, object_name=self.name, old_value=old_value, new_value=new_value)


# Simple ON-OFF switch
class Switch(ComponentPrimitive):
    def __init__(self, name: str):
        super().__init__(name, 0)

    def _new_value_allowed_set(self):
        return 0, 1


# Multi-state Switch
class Dial(Switch):
    """Deprecated. Use Slider instead."""
    def __init__(self, name, number_of_positions: int):
        super().__init__(name)
        self.number_of_positions = number_of_positions

    def update_value(self, value):
        new_value = round(value / 1023 * (self.number_of_positions - 1))
        return super().update_value(new_value)

    def _new_value_allowed_set(self):
        return range(0, self.number_of_positions)


# Has a value between MIN and MAX
class Slider(ComponentPrimitive):
    def __init__(self, name: str, minimum: int, maximum: int, initial_value: int = None):
        initial_value =  (minimum + maximum)//2 if initial_value is None else initial_value
        super().__init__(name, initial_value)
        self.minimum = minimum
        self.maximum = maximum

    def _new_value_allowed_set(self):
        return range(self.minimum, self.maximum + 1)


# Slider used specifically for Joystick
class Axis(Slider):
    def __init__(self, name: str):
        super().__init__(name, 0, 1023)



__all__ = ["Component", "ComponentPrimitive", "Switch", "Dial", "Slider", "Axis"]
