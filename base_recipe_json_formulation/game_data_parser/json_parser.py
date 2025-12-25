# I need to load various game json files, and search for specific key value pairs in each json.
# Those key-value pair key names and values are dependent on what type of json file it is.
# For example, "base_recipes" and "alternate_recipes" have different key name and values needed for extraction
# Than the key values that are needed from "machines"

# I have 3 types of json files I need to parse
# 1. base_recipes and alternate_recipes
# a. mProducedIn
# b. mIngredients
# c. mProduct


# 2. machines
# a. mPowerConsumption

# 3. progression

# a. mRecipes
# b. mTechTier

# Each of these key names have several different sub dictionaries that we actually need to access the values from.
# For example, mProduct ultimately has a key with a value of ObjectName that we need to access the value from
# I will assume that the json files are all strucutured similarly to each other in their respective groups.

# I will define specific key_chains for each item I need:

# Key chains for base_recipes and alternate_recipes

# ["mIngredients", "ItemClass", "ObjectName"] -> Value at ObjectName
# ["mIngredients", "Amount"] -> Value at Amount

# ["mProduct","ItemClass", "ObjectName"] -> Value at ObjectName
# ["mProduct", "Amount"] -> Value at Amount

import json

from abc import ABC, abstractmethod
from typing import Optional

from pathlib import Path
from ...common.list_dict_helpers import *
from ...common.list_dict_action import CorrespondingListDict
from ..common import BASE_DATA_DIRECTORY
from ..common import RECIPE_DICT_IDENT_KEY_VALUE, RECIPE_DICT_KEY, RECIPE_KEY_LISTS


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
        key_list: list[str],
        base_dict_ident_key: list[tuple[str, str]],
        list_dic_key: str,
    ):
        self.base_dir: Path = base_dir
        self.key_list: list[str] = key_list
        self.base_dict_ident_key: list[tuple[str, str]] = base_dict_ident_key
        self.list_dic_key: str = list_dic_key
        self.json_list: list[dict] = []

    @abstractmethod
    def run_json_parser(self, key_list: list[str], base_dict_type_key: str):
        pass

    def open_load_json(self, json_file: Path):
        with open(json_file, "r", encoding="utf-8") as f:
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
        key_list: list[tuple[str, str]],
        action_params: list[Any],
        enforce_value: bool = True,
        enforce_value_true: bool = True,
    ) -> list[dict]:
        temp_list_dict = manipulate_list_dict(
            list_dict=list_dict,
            key_list=key_list,
            action=CorrespondingListDict(action_params),
            enforce_value=enforce_value,
            enforce_value_true=enforce_value_true,
        )
        return temp_list_dict
 
    def add_key_values_in_dict_and_append(
        self,
        list_dict: list[dict],
        key_list: list[tuple[str, str]],
        action_params: list[Any],
        enforce_value: bool = False,
        enforce_value_true: bool = True,
        ) -> list[dict]:
        temp_list_dict = manipulate_list_dict(
            list_dict=list_dict,
            key_list=key_list,
            action=CorrespondingListDict(action_params),
            enforce_value=enforce_value,
            enforce_value_true=enforce_value_true,
        )
        return temp_list_dict


    

    def parse_json(self):
        for json_file in self.base_dir.rglob("*.json"):
            self.open_load_json(json_file)
            self.run_json_parser()


class RecipeJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            base_dir=Path(BASE_DATA_DIRECTORY),
            key_list=RECIPE_KEY_LISTS,
            base_dict_ident_key=RECIPE_DICT_IDENT_KEY_VALUE,
            list_dic_key=RECIPE_DICT_KEY,
        )

    def run_json_parser(self):
        recipe_list_dict = self.find_base_list_dict(list_dic = self.base_dir,
                                                    key_list = self.base_dict_ident_key,
                                                    action_params = [RECIPE_DICT_KEY])
        
        recipe_list_dict = self.add_key_values_in_dict_and_append(list_dic = recipe_list_dict,
                                                    key_list = self.key_list,
                                                    action_params = [RECIPE_DICT_KEY,None]) #figure out what these should be
