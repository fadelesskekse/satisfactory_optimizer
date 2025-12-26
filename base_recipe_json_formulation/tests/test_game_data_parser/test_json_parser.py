from pathlib import Path

import pytest

from ...game_data_parser.json_parser import RecipeJsonParser
from common.list_dict_helpers import ListSiftAlgorithms as LSA


def test_open_load_json_with_incorrect_return_type(monkeypatch: pytest.MonkeyPatch):
    fake_path = Path("fake_path.json")

    def fake_json_load(f):
        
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
        
def test_find_base_list_dict_if_call_to_corresponding_key_value_returns_str(monkeypatch: pytest.MonkeyPatch):
    
    recipe_loader = RecipeJsonParser()
    
    test_dict = {"mProducedIn": "test_produced_in", "mIngredients":"test_ingredient"}
    test_list_dict: list[dict] = [test_dict.copy() for _ in range(2)]
    
    test_key_list = [("mProduced","hi"), ("mIngred","hi")]
    test_key_value_enforce: tuple[bool,bool] = (True,True) #First element shoudl be false for this function
    
    test_corresponding_key = "Classes"
    
    
    def fake_corresponding_value(list_dict=test_list_dict,
                                 key_list= test_key_list,
                                 corresponding_key = test_corresponding_key,
                                 num_resp = 1,
                                 key_value_enforce = test_key_value_enforce):
        
        
        return "test_str"
        #return test_list_dict
        
    
    monkeypatch.setattr("common.list_dict_helpers.ListSiftAlgorithms.corresponding_value", 
                    fake_corresponding_value)
    
    
    
    with pytest.raises(TypeError):
    
        recipe_loader.find_base_list_dict(list_dict = test_list_dict,
                                        key_list = test_key_list,
                                        corresponding_key=test_corresponding_key,
                                       )  
        
def test_find_base_list_dict_if_call_to_corresponding_key_value_returns_list_dict(monkeypatch: pytest.MonkeyPatch):
    
    recipe_loader = RecipeJsonParser()
    
    test_dict = {"mProducedIn": "test_produced_in", "mIngredients":"test_ingredient"}
    test_list_dict: list[dict] = [test_dict.copy() for _ in range(2)]
    
    test_key_list = [("mProduced","hi"), ("mIngred","hi")]
    test_key_value_enforce: tuple[bool,bool] = (True,True) #First element shoudl be false for this function
    
    test_corresponding_key = "Classes"
    
    
    def fake_corresponding_value(list_dict=test_list_dict,
                                 key_list= test_key_list,
                                 corresponding_key = test_corresponding_key,
                                 num_resp = 1,
                                 key_value_enforce = test_key_value_enforce):
        
        
        return test_list_dict
        #return "str"
        
    
    monkeypatch.setattr("common.list_dict_helpers.ListSiftAlgorithms.corresponding_value", 
                    fake_corresponding_value)
    
    try:
        recipe_loader.find_base_list_dict(
        list_dict=test_list_dict,
        key_list=test_key_list,
        corresponding_key=test_corresponding_key,
    )
        assert True
        
    except TypeError:
        
        assert False
    
    
  