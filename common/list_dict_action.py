
from abc import ABC, abstractmethod
from list_dict_helpers import *
from typing import Callable

class ActionOutputHandlerData:
    def __init__(self):
        self.temp_list: list[Any] = [],
        self.temp_dict: dict = {},
        self.ctr: int = 0
    
class ListDictAction:
    def __init__(self, params: dict):
        self.params = params
        self.output_handler_data = ActionOutputHandlerData()
        
    @abstractmethod
    def func(self,params: dict):
        pass
        

class CorrespondingListDict(ListDictAction):
    
    default_params = {
        "corresponding_key_name": None,
        "relevant_dict": None,
        "dict": None,
        "key": None,
    }
    
    def __init__(self, param_list: list[Any]):
        
        params = self.default_params.copy()
        for param_key, param_val in zip(params.keys(),param_list):
            params[param_key] = param_val

        super().__init__(params)
        
    def func(self) -> list[dict]:
        ctr += 1
        
        if ctr > 1:
            raise ValueError(f"CorrespondingListDict should only be called once and it was called more than once. ")
        
        dict = self.params.get("relevant_dict")
        corresponding_key_name = self.params.get("corresponding_key_name")
        
        return dict.get(corresponding_key_name)
    
class AddKeyValuesInDict(ListDictAction):
    def __init__(self, params,):
        super().__init__(params)
        
    def func(self) -> list[dict]:
        #params should consist of 
        
        
    
