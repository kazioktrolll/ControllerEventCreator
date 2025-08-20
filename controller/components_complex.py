# This file contains a family of objects: 'complex components'.
# Complex components are a collection of 'primitive component' objects.
# They have multiple int-type values, and when updating those values they return a list of Events based on their components' Events

from abc import ABC, abstractmethod
try:
    from event import Event
    from components_primitive import Component, Axis, Switch, ComponentPrimitive
except ImportError:
    from .components_primitive import Component, Axis, Switch, ComponentPrimitive
    from .event import Event


class ComponentComplex(Component, ABC):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self._components = self.define_components()
        self._size = len(self._components)

    @abstractmethod
    def define_components(self) -> tuple[ComponentPrimitive, ...]:
        ...

    def update_values(self, values: tuple[int, ...]) -> tuple[Event, ...]:
        if self.disabled:
            return ()
        assert len(values) == self._size
        events = []
        for component, value in zip(self._components, values):
            event = component.update_value(value)
            if event is not None:
                events.append(self._changed_value_event(event))
        return tuple(events) if events else ()

    def get_values(self) -> tuple[int, ...]:
        vals = [comp.get_value() for comp in self._components]
        return tuple(vals)

    def _changed_value_event(self, sub_event: Event) -> Event:
        return Event(event_type="complex_value_change",
                     class_name = self.__class__.__name__,
                     object_name=self.name,
                     sub_object_name=sub_event.object_name,
                     old_value=sub_event.old_value,
                     new_value=sub_event.new_value)


class ActionGroup(ComponentComplex):
    def __init__(self, name: str, size: int):
        self.size = size
        super().__init__(name)

    def define_components(self):
        return tuple([Switch(str(i)) for i in range(self.size)])

    def __getitem__(self, item: int) -> Switch:
        return self._components[item]


class Joystick(ComponentComplex):
    def define_components(self):
        return (
            Axis("x"),
            Axis("y"),
            Axis("z"),
            Switch("button")
        )

    @property
    def x_axis(self):
        return self._components[0]

    @property
    def y_axis(self):
        return self._components[1]

    @property
    def z_axis(self):
        return self._components[2]

    @property
    def button(self):
        return self._components[3]


__all__ = ["ComponentComplex", "ActionGroup", "Joystick"]
