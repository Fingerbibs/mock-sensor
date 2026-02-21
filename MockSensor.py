from enum import Enum

class SensorType(Enum):
   TEMPERATURE = 0
   MOTION = 1

class MockSensor:

    device_id = None
    sensor_type = None
    is_connected = False
    _reading = 0

    def __init__(self, id: int, type: int):
        self.device_id = id
        self.sensor_type = SensorType(type)
        self.connect()

    def connect(self) -> None:
        self.is_connected = True

    def disconnect(self) -> None:
        self.is_connected = False
    
    def get_reading(self) -> float:
        if not self.is_connected:
            raise ConnectionError("Sensor is not connected")
        return self._reading

    def set_reading(self, value: int) -> None:
        if not isinstance(value, (int, float)):
            raise TypeError("Value must be a number")
        if not (-50 <= value <= 150):
            raise ValueError("Value out of range")

        self._reading = value
    
    def reset(self) -> None:
        self._reading = 0
        self.disconnect()