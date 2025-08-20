class Event:
    """
    **Accepted Event types:**
        primitive_value_change:
            - class_name
            - object_name
            - old_value
            - new_value
        complex_value_change:
             - class_name
             - object_name
             - sub_object_name
             - old_value
             - new_value
    """

    def __init__(self, event_type: str, class_name: str, object_name: str, old_value: int, new_value: int, sub_object_name: str = None):
        self.type = event_type
        self.class_name = class_name
        self.object_name = object_name
        self.sub_object_name = sub_object_name
        self.old_value = old_value
        self.new_value = new_value


