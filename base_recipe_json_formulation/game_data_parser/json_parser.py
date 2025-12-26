import json
from abc import ABC
from pathlib import Path

from common.list_dict_helpers import ListSiftAlgorithms as LSA
from ..common import BASE_DATA_DIRECTORY
from ..common import RECIPE_DICT_IDENT_KEY_VALUE, RECIPE_DICT_KEY, RECIPE_KEY_LISTS
from ..common import MACHINE_DICT_IDENT_KEY_VALUE, MACHINE_DICT_KEY, MACHINE_KEY_LISTS
from ..common import EXTRACTOR_DICT_IDENT_KEY_VALUE, EXTRACTOR_DICT_KEY, EXTRACTOR_KEY_LISTS
from ..common import WATER_DICT_IDENT_KEY_VALUE, WATER_DICT_KEY, WATER_KEY_LISTS
from ..common import SCHEMATIC_DICT_IDENT_KEY_VALUE, SCHEMATIC_DICT_KEY, SCHEMATIC_KEY_LISTS
from ..common import GENERATOR_DICT_IDENT_KEY_VALUE, GENERATOR_DICT_KEY, GENERATOR_KEY_LISTS
# Now start working on parsing logic for recipe subclass

# SOLID PRINCIPLES:

# S: Single Responsibility Principle
# Each class should have a single job or responsbility.


# O: Open/Closed Principle:
# Classes should be open to extension but closed to modification.
# In order to extend the functionality of your class, you should not
# have to change the existing definition of the class. Instead, design
# using inheritance such that you can append new subclasses to create new behavior
# instead of changing the already made class.


# L: Liskov Substitution Principle
# Subclasses should be able to substitute for their parent classes without any issues emerging from doing so.
# In otherwords, don't override functionatliy in your base class in a way that break your system if you substituted your
# subclass in place of your base class. #Think of a subclass square with def setwidth{self.set_width = self.set_height = a}.
# Now think of using square.setwidth in replace of rectangle.setwidth in a system that expects rectangle behavior, this
# subclass is breaks the functionality of the sytem if it expects rectangle behavior.

# I: Interface Segregation Principle
# Opt for many specific interfaces over one combined interface.

# D: Dependency Inversion Principle
# Your classes should depend on abstraction classes, not concrete ones.


class JsonParser(ABC):
    def __init__(
        self,
        base_dir: Path,
        key_list: list[tuple[str, None]],
        base_dict_ident_key: tuple[str, str],
        list_dic_key: str,
    ):
        self.base_dir: Path = base_dir
        self.key_list: list[tuple[str, None]] = key_list
        self.base_dict_ident_key: tuple[str, str] = base_dict_ident_key
        self.list_dic_key: str = list_dic_key
        self.json_list: list[dict] = []

    def open_load_json(self, json_file: Path):
        with open(json_file, "r", encoding="utf-16") as f:
            loaded_json: list[dict] = json.load(f)

            if not isinstance(loaded_json, list) or not all(
                isinstance(item, dict) for item in loaded_json
            ):
                raise TypeError(
                    f"Expected a list of dictionaries from game file {json_file},"
                    f"Either the loaded_json is not a list, or not all items are dictionaries in that list. "
                )

            self.json_list: list[dict] = loaded_json

    def find_base_list_dict(
        self,
        list_dict: list[dict],
        key_list: tuple[str, str],
        corresponding_key: str,
        num_resp: int = 1,
        key_value_enforce: tuple[bool, bool] = (True, True),
    ) -> list[dict]:
        temp_list_dict = LSA.corresponding_value(
            list_dict=list_dict,
            key_list=key_list,
            corresponding_key=corresponding_key,
            num_resp=num_resp,
            key_value_enforce=key_value_enforce,
        )
        
        if isinstance(temp_list_dict,list) == 0  or all(isinstance(dicts,dict) for dicts in temp_list_dict) == 0:
            raise TypeError(f"find_base_list_dict() requires corresponding_list_dict() to return a list[dict]")

        if len(temp_list_dict) == 0:
            raise ValueError(
                "Output of find_base_list_dict should be a list of dicts, it is empty."
                f"Type is {type(temp_list_dict)}"
            )
        return temp_list_dict

    def generate_list_dict_on_desired_keys(
        self,
        list_dict: list[dict],
        key_list: list[tuple[str, None]],
        key_value_enforce: tuple[bool, bool] = (False, True),
    ) -> list[dict]:
        
        if key_value_enforce[0] == True:
            raise ValueError("For generate_list_dict_on_desired_keys(), key_value_enforce[0] should always be false, it was True")
            
        
        temp_list_dict = LSA.add_key_value_pair_to_dict_and_append_list_dict(
            list_dict=list_dict,
            key_list=key_list,
            key_value_enforce=key_value_enforce,
        )
        if len(temp_list_dict) == 0:
            raise ValueError(
                "Output of generate_list_dict_on_desired_keys should be a list of dicts, it is empty."
                f"Type is {type(temp_list_dict)}"
            )
        
        if len(temp_list_dict) != len(list_dict):
            raise ValueError(" Input to generate_list_dict_on_desired_keys() should have same length as output."
                             f"Input is of size: {len(list_dict)}, output is of size {len(temp_list_dict)}")

        return temp_list_dict

    def run_json_parser(self) -> list[dict]:
        list_dict = self.find_base_list_dict(
            list_dict=self.json_list,
            key_list=self.base_dict_ident_key,
            corresponding_key=self.list_dic_key,
            num_resp=1,
        )
        
        #if list_dict is same length before and after the function below

        list_dict = self.generate_list_dict_on_desired_keys(
            list_dict=list_dict,
            key_list=self.key_list,
        )

        if len(list_dict) == 0:
            raise ValueError(
                "The output of run_json_parser should be a list of dicts, it is empty."
                f"Type is {type(list_dict)}"
            )

        return list_dict

    def parse_json(self) -> list[dict]:
        list_dict: list[dict] = []
        for json_file in self.base_dir.rglob("*.json"):
            self.open_load_json(json_file)
            list_dict = self.run_json_parser()

        if len(list_dict) == 0:
            raise ValueError(
                "The output of Parse Json should be a list of dicts, it is empty."
                f"Type is {type(list_dict)}"
            )

        return list_dict


class RecipeJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=RECIPE_KEY_LISTS,
            base_dict_ident_key=RECIPE_DICT_IDENT_KEY_VALUE,
            list_dic_key=RECIPE_DICT_KEY,
        )
        
class MachineJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=MACHINE_KEY_LISTS,
            base_dict_ident_key=MACHINE_DICT_IDENT_KEY_VALUE,
            list_dic_key=MACHINE_DICT_KEY,
        )
        
class ExtractorJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=EXTRACTOR_KEY_LISTS,
            base_dict_ident_key= EXTRACTOR_DICT_IDENT_KEY_VALUE,
            list_dic_key=EXTRACTOR_DICT_KEY,
        )

class WaterJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=WATER_KEY_LISTS,
            base_dict_ident_key=WATER_DICT_IDENT_KEY_VALUE,
            list_dic_key=WATER_DICT_KEY,
        )

class SchematicJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=SCHEMATIC_KEY_LISTS,
            base_dict_ident_key=SCHEMATIC_DICT_IDENT_KEY_VALUE,
            list_dic_key=SCHEMATIC_DICT_KEY,
        )

class GeneratorJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=GENERATOR_KEY_LISTS,
            base_dict_ident_key=GENERATOR_DICT_IDENT_KEY_VALUE,
            list_dic_key=GENERATOR_DICT_KEY,
        )
     