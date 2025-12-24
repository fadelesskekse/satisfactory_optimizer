from pathlib import Path

import pytest

from ...game_data_parser.json_parser import recipe_json_parser


def test_open_load_json_with_incorrect_return_type(monkeypatch: pytest.MonkeyPatch):
    
    fake_path = Path("fake_path.json")
    
    def fake_json_load(f):
        print("I entered here")
        return {"list1": [1,2,3], "list2": [4,5,6]} #Incorrectly returns a dictionary of lists instead of a list of dictionaries
        #return [{"test1" : 1}]
    
    def fake_open(fake_path, mode="r", encoding=None):
        
        class FakeOpen:
            def __enter__(self):
                return None  # Dummy file object
            def __exit__(self, exc_type, exc_value, traceback):
                pass
            
        return FakeOpen()  # Dummy context manager
  
   
    monkeypatch.setattr("json.load", fake_json_load)
    monkeypatch.setattr("builtins.open", fake_open)
    

    recipe_loader = recipe_json_parser()
    
    with pytest.raises(TypeError):
        recipe_loader.open_load_json(fake_path) #Need to pass a Path Value
  
def test_open_load_json_with_correct_return_type(monkeypatch: pytest.MonkeyPatch):
    
    fake_path = Path("fake_path.json")
    
    def fake_json_load(f):
        return [{"test1": 1},{"test2": 2}] #Incorrectly returns a dictionary of lists instead of a list of dictionaries
    
    def fake_open(fake_path, mode="r", encoding=None):
        
        class FakeOpen:
            def __enter__(self):
                return None  # Dummy file object
            def __exit__(self, exc_type, exc_value, traceback):
                pass
            
        return FakeOpen()  # Dummy context manager
   
    monkeypatch.setattr("json.load", fake_json_load)
    monkeypatch.setattr("builtins.open", fake_open)
    

    recipe_loader = recipe_json_parser()
    recipe_loader.open_load_json(fake_path) #Need to pass a Path Value
    
    succeed = False
    
    if isinstance(recipe_loader.json_list, list) and all(isinstance(item, dict) for item in recipe_loader.json_list):
        print("Both conditions met")
        succeed = True
        
    assert succeed

    
    

