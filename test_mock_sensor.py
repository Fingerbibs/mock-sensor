import pytest #type: ignore
import yaml #type: ignore

from MockSensor import MockSensor
from populate_config import populate_config

# populate config file with tests
NUMBER_CASES = 1000
populate_config(NUMBER_CASES)

# open config file
with open("config.yaml", "r") as f:
    test_cases = yaml.safe_load(f)["test_cases"]

# test each case
@pytest.mark.parametrize("case", test_cases)
def test_sensor_reading(case):
    sensor = MockSensor(case["device_id"], case["sensor_type"])
    
    if "expected_error" in case:
        for error in case["expected_error"]:
            print(error)
            match error:
                case "ValueError":
                    with pytest.raises(ValueError):
                        sensor.set_reading(case["reading"])
            
                case "TypeError":
                    with pytest.raises(TypeError):
                        sensor.set_reading(case["reading"])

                case "ConnectionError":
                    if "connected" in case and not case["connected"]:
                        sensor.disconnect()
                        with pytest.raises(ConnectionError):
                            sensor.get_reading()
    else:
        sensor.set_reading(case["reading"])

        if "expected" in case:
            assert sensor.get_reading() == case["expected"]