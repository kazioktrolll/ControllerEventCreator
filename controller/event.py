try:
    from component import Component
except ImportError:
    from .component import Component


class Event:
    """
    **Accepted Event types:**
        value_change:
            - class_name
            - subject
            - old_value
            - new_value
    """

    def __init__(self, event_type: str, class_name: str, subject: Component, old_value: int, new_value: int):
        self.type = event_type
        self.class_name = class_name
        self.subject = subject
        self.old_value = old_value
        self.new_value = new_value


