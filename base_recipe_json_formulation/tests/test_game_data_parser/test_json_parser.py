from pathlib import Path

import pytest

from ...game_data_parser.json_parser import RecipeJsonParser
from common.list_dict_helpers import ListSiftAlgorithms as LSA


def test_open_load_json_with_incorrect_return_type(monkeypatch: pytest.MonkeyPatch):
    fake_path = Path("fake_path.json")

    def fake_json_load(f):
        print("I entered here")
        return {
            "list1": [1, 2, 3],
            "list2": [4, 5, 6],
        }  # Incorrectly returns a dictionary of lists instead of a list of dictionaries
        # return [{"test1" : 1}]

    def fake_open(fake_path, mode="r", encoding=None):
        class FakeOpen:
            def __enter__(self):
                return None  # Dummy file object

            def __exit__(self, exc_type, exc_value, traceback):
                pass

        return FakeOpen()  # Dummy context manager

    monkeypatch.setattr("json.load", fake_json_load)
    monkeypatch.setattr("builtins.open", fake_open)

    recipe_loader = RecipeJsonParser()

    with pytest.raises(TypeError):
        recipe_loader.open_load_json(fake_path)  # Need to pass a Path Value


def test_open_load_json_with_correct_return_type(monkeypatch: pytest.MonkeyPatch):
    fake_path = Path("fake_path.json")

    def fake_json_load(f):
        return [
            {"test1": 1},
            {"test2": 2},
        ]  # Incorrectly returns a dictionary of lists instead of a list of dictionaries

    def fake_open(fake_path, mode="r", encoding=None):
        class FakeOpen:
            def __enter__(self):
                return None  # Dummy file object

            def __exit__(self, exc_type, exc_value, traceback):
                pass

        return FakeOpen()  # Dummy context manager

    monkeypatch.setattr("json.load", fake_json_load)
    monkeypatch.setattr("builtins.open", fake_open)

    recipe_loader = RecipeJsonParser()
    recipe_loader.open_load_json(fake_path)  # Need to pass a Path Value

    succeed = False

    if isinstance(recipe_loader.json_list, list) and all(
        isinstance(item, dict) for item in recipe_loader.json_list
    ):
        print("Both conditions met")
        succeed = True

    assert succeed


def test_generate_list_dict_on_desired_keys_bad_key_enforce():
    recipe_loader = RecipeJsonParser()
    
    test_dict = {"mProducedIn": "test_produced_in", "mIngredients":"test_ingredient"}
    test_list_dict: list[dict] = [test_dict.copy() for _ in range(2)]
    
    test_key_list = [("mProduced",None), ("mIngred",None)]
    test_bad_key_value_enforce: tuple[bool,bool] = (True,True) #First element shoudl be false for this function
    
    with pytest.raises(ValueError):
        
        test_list_dict = recipe_loader.generate_list_dict_on_desired_keys(list_dict = test_list_dict,
                                                                      key_list = test_key_list,
                                                                      key_value_enforce=test_bad_key_value_enforce)
        

def test_generate_list_dict_on_desired_keys_unequal_input_output_length(monkeypatch: pytest.MonkeyPatch):
    
    recipe_loader = RecipeJsonParser()
    
    test_dict = {"mProducedIn": "test_produced_in", "mIngredients":"test_ingredient"}
    test_list_dict: list[dict] = [test_dict.copy() for _ in range(2)]
    
    test_key_list = [("mProduced",None), ("mIngred",None)]
    test_bad_key_value_enforce: tuple[bool,bool] = (False,True) #First element shoudl be false for this function
    
    def fake_add_key_value_pair_to_dict_and_append_list_dict(list_dict = test_list_dict,
                                                                      key_list = test_key_list,
                                                                      key_value_enforce=test_bad_key_value_enforce):
        return [{"test": "value"}]
    
    
    
    monkeypatch.setattr("common.list_dict_helpers.ListSiftAlgorithms.add_key_value_pair_to_dict_and_append_list_dict", 
                        fake_add_key_value_pair_to_dict_and_append_list_dict)
    
    with pytest.raises(ValueError):
        
        test_list_dict = recipe_loader.generate_list_dict_on_desired_keys(list_dict = test_list_dict,
                                                                      key_list = test_key_list,
                                                                      key_value_enforce=test_bad_key_value_enforce)
    