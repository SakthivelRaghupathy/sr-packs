import os

from sr_packs.utils import (
    save_json,
    load_json
)


def test_json_save_load():

    test_data = {
        "name": "sakthi",
        "age": 21
    }

    save_json("temp.json", test_data)

    loaded = load_json("temp.json")

    assert loaded == test_data

    os.remove("temp.json")