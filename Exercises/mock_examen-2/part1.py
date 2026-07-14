import json
import base64


def load_decoded_data(filepath):
    with open(filepath, "r") as f:
        data = f.read()
        decoded = base64.b64decode(data).decode("utf-8")
        return json.loads(decoded)


custom_filter_criteria = {
    "ram": 128,
    "min_processor_speed": 4.0,
    "min_hard_disk": 2048
}


def filter_computers(dataset, criteria):
    required_ram = criteria.get('ram')
    required_min_processor_speed = criteria.get('min_processor_speed')
    required_min_hard_disk = criteria.get('min_hard_disk')

    filtered = list(filter(
        lambda computer: (
                computer.get('RAM') >= required_ram and
                computer.get('processor_speed') >= required_min_processor_speed and
                computer.get('hard_disk_capacity') >= required_min_hard_disk
        ),
        dataset
    ))

    return filtered


if __name__ == "__main__":
    dataset = load_decoded_data("data.txt")
    result = filter_computers(dataset, custom_filter_criteria)
    print(json.dumps(result, indent=2))