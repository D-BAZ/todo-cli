import json
import os
from os.path import expanduser

tasks_dir_path = os.path.join(expanduser("~"), ".config", "todo-cli")
tasks_flie_path = os.path.join(tasks_dir_path, "tasks.json")


def try_read():
    if not os.path.exists(tasks_dir_path):
        os.makedirs(tasks_dir_path)
    try:
        with open(tasks_flie_path, "r") as file:
            data = json.load(file)["tasks"]

    except (FileNotFoundError, TypeError, json.decoder.JSONDecodeError):
        print("Json file not found, creating one")
        default_state = {"tasks": []}
        with open(tasks_flie_path, "w") as file:
            json.dump(default_state, file)
        data = try_read()

    return data


def write(data):
    if not os.path.exists(tasks_dir_path):
        os.makedirs(tasks_dir_path)
    with open(tasks_flie_path, "w") as file:
        data = {"tasks": data}
        json.dump(data, file)


if __name__ == "__main__":
    print("hi")
