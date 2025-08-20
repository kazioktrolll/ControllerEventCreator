from serial import Serial, SerialException
import re
try:
    from event import Event
    from components_primitive import Switch, Axis, ComponentPrimitive
    from components_complex import ActionGroup, Joystick, ComponentComplex
except ImportError:
    from .event import Event
    from .components_primitive import Switch, Axis, ComponentPrimitive
    from .components_complex import ActionGroup, Joystick, ComponentComplex


class Controller:
    def __init__(self, serial_port: Serial = None, comport: str = 'COM3', timeout: float = .1):
        if serial_port is None:
            try:
                serial_port = Serial(port=comport, timeout=timeout)
            except SerialException:
                raise SerialException(f"Could not open serial port {comport}")
        self.serial_port = serial_port
        self.buffer: str = ''

        start_char = re.escape('@')
        end_char = re.escape('&')
        self.line_escape_pattern = re.compile(f"{start_char}(?P<line>.*?){end_char}")

        # Init parts
        self.components = {
            "state": Switch("state"),
            "jst_L": Joystick("jst_L"),
            "jst_R": Joystick("jst_R"),
            "action_groups": ActionGroup("action_groups", 10),
            "switch_red_L": Switch("switch_red_L"),
            "switch_red_R": Switch("switch_red_R"),
            "butt_blue_L": Switch("butt_blue_L"),
            "butt_blue_R": Switch("butt_blue_R"),
            "knob_L": Axis("knob_L")
        }

    # Composite function responsible for handling input data:
    def handle_data(self) -> list[Event]:
        # Check if there is any input data, if there is - clean it up and push to the nest step
        # Expected input format (all in one line, connected by spaces):
        # @state: 0;
        # jst_L: x, y, z, b;
        # jst_R: x, y, z, b;
        # action_groups: s1, s2, s3, s4, s5, s6, s7, s8, s9, s10;
        # switch_red_L: s;
        # switch_red_R: s;
        # butt_blue_L: s;
        # butt_blue_R: s;
        # knob_L: s&

        line = self.read_data()
        # If the data is not corrupted, format it to array of 'int' and push further
        raw_values = self.format_data(line)
        # Take the array of values and push it to appropriate components
        events = self.push_data(raw_values)
        return events

    # Reads input data from Serial Port, returns non-formatted last correct line from '@' to '&'
    def read_data(self) -> str | None:
        # 1. Read all data from the serial port and add it to the buffer
        new_data: bytes = self.serial_port.read_all()
        decoded: str = new_data.decode()
        self.buffer += decoded

        # 2. Search for the first match
        match = self.line_escape_pattern.search(self.buffer)
        if match:
            sequence: str = match.group('line')
            # Remove processed part from buffer
            self.buffer = self.buffer[match.end():]

            return sequence
        return None

    # Formats line of input data into dictionary {name_of_component: values_for_the_component}
    def format_data(self, line: str) -> dict[str, int | tuple[int, ...]]:
        if not line:
            return {}

        raw_values = line.split("; ")
        if not len(raw_values) == self.number_of_components:  # Check if number of values matches expectations
            return {}

        components = {}
        for component_data in raw_values:
            name, values = component_data.split(": ")
            if ", " in values:
                values = tuple([int(val) for val in values.split(", ")])
            else:
                values = int(values)
            components[name] = values
        return components

    # Spreads formatted input data into all the components
    def push_data(self, components: dict[str, int | tuple[int, ...]]) -> list[Event]:
        if not components:
            return []

        events = []
        for name, values in components.items():
            component = self.components[name]
            new_events = None
            if isinstance(component, ComponentPrimitive):
                new_events = component.update_value(values)
            elif isinstance(component, ComponentComplex):
                new_events = component.update_values(values)

            if new_events is None: continue
            if isinstance(new_events, Event):
                events.append(new_events)
                continue
            if isinstance(new_events, tuple):
                events += list(new_events)
                continue
        if len(events) == 0: return []
        return events

    def tick(self) -> list[Event]:
        return self.handle_data()

    @property
    def number_of_components(self) -> int:
        return len(self.components.values())

    @property
    def state(self) -> int:
        return self.components['state'].get_value()

    @property
    def jst_L(self) -> Joystick:
        return self.components['jst_L']

    @property
    def jst_R(self) -> Joystick:
        return self.components['jst_R']

    @property
    def AG(self) -> ActionGroup:
        return self.components['action_groups']

    @property
    def switch_red_L(self) -> Switch:
        return self.components['switch_red_L']

    @property
    def switch_red_R(self) -> Switch:
        return self.components['switch_red_R']

    @property
    def butt_blue_L(self) -> Switch:
        return self.components["butt_blue_L"]

    @property
    def butt_blue_R(self) -> Switch:
        return self.components["butt_blue_R"]

    @property
    def knob_L(self) -> Axis:
        return self.components["knob_L"]
