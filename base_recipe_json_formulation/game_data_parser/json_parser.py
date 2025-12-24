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
        base_dict_ident_key: tuple[str, str],
        list_dic_key: str,
    ):
        self.base_dir: Path = base_dir
        self.key_list: list[str] = key_list
        self.base_dict_ident_key: tuple[str, str] = base_dict_ident_key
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

    #Can I use this to filter? If I pass in the key_list: [(mProducedIn,"assembler"),(mProducedIn,"constructor")], I believe I can
    #only append recipes to recipe_list_dict that are made in a list of machines I have specified.
    
    #If I also want to be able to use the exception, here, my list would be of the size of allowed machines, yet my recipe_dict would in
    #most cases only be of size 1 since normally there is only one machien that makes an item.
    
    #Maybe I could use len(unique # of key[0] values, that way using mProducedin over and over would only require the len(recipe_dict)
    #to be 1 
    
    #Or I make the second element of tuples in key_list to be a list of strs, and check if key_value matches any of them.
    def list_dict_keys_values_grab(
        self,
        json_list: list[dict],
       # key_list: list[tuple[str, str|None]], #maybe change second value of tuple to a list[str]
        key_list: list[tuple[str, list[str]|None]],

    ) -> list[dict]:
        recipe_list_dict: list[dict] = []

        for dicts in json_list:
            recipe_dict: dict = {}

            for key in key_list:  # for every key in key_list, store the key_value pair in our own dict. The key is of type tuple
                key_value = dicts.get(
                    key[0]
                )  # key[0] is the key name. key[1] is the optional enforced value that key[0] needs to have
                # to append dicts.get

                if key[1] is not None: 
                    if key_value in key[1]: #If key_value matches at least one value in key[1]
                        recipe_dict[key[0]] = key_value
                else:
                    recipe_dict[key[0]] = key_value
                    
            if len(recipe_dict) != len(key_list):
                raise ValueError(
                    f"There should be exactly {len(key_list)} number of dictionaries in recipe_list_dict."
                    f"There is currently {len(recipe_list_dict)} number of dictionaries in it."
                )

            recipe_list_dict.append(
                recipe_dict
            )  # for this recipe, store its dictionary in our list



    def parse_json(self):
        for json_file in self.base_dir.rglob("*.json"):
            self.open_load_json(json_file)
            self.run_json_parser()


class RecipeJsonParser(JsonParser):
    def __init__(self):
        super().__init__(
            Path(BASE_DATA_DIRECTORY),
            RECIPE_KEY_LISTS,
            RECIPE_DICT_IDENT_KEY_VALUE,
            RECIPE_DICT_KEY,
        )

    def run_json_parser(self):
        pass

        # recipe_list: list[dict] = self.list_dict_selector()

        # do the acutal parsing here.

        # for recipes in recipe_list:
