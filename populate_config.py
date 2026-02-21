import yaml
import random

test_cases = []

def populate_config(number_cases: int) -> None:
    # poplate test_cases with number_cases
    for id in range(number_cases):
        # populate individual case
        case = {}
        case["device_id"] = f"{id:03d}"
        case["sensor_type"] = random.randint(0,1)
        case["connected"] = random.choice([True, False])
        if random.choice([True, False]):
            case["reading"] = random.randint(-100,200)
        else:
            case["reading"] = "INVALID"
        
        # check and handle case errors
        if case["connected"] and isinstance(case["reading"], int) and (-50 <= case["reading"] <= 150):
            case["expected"] = case["reading"]
        else:
            case["expected_error"] = []

            if not isinstance(case["reading"], (int, float)):
                case["expected_error"].append("TypeError")
            elif not(-50 <= case["reading"] <= 150):
                case["expected_error"].append("ValueError")
            if not case["connected"]:
                case["expected_error"].append("ConnectionError")

        test_cases.append(case)
    
    # dump test_cases into config
    with open("config.yaml", "w") as f:
        yaml.dump({"test_cases": test_cases}, f, default_flow_style=False, indent=4)

if __name__ == '__main__':
    populate_config(100)