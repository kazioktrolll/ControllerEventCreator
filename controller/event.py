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

    def __init__(self, event_type: str, **kwargs):
        kwargs["type"] = event_type
        self.kwargs = kwargs

    def __getattr__(self, item):
        if item in self.kwargs:
            return str(self.kwargs[item])
        raise AttributeError(f"{self.__class__.__name__} object has no attribute {item}")
