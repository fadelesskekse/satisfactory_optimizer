class ListDictHelpers:
    
    #----------------------Methods Defining What to do with the matched key_value pair-------------------
    
    @staticmethod #Pass an individual dict from the list and check if it has a correct key_value_pair
    def key_value_match(dict: dict,key_value_pair: tuple[str,str|None], enforce_value: bool = False, enforce_value_true: bool = True) -> bool:
        
        dict_value = dict.get(key_value_pair[0])
        
        if dict_value is not None: #Then the key was found
         
            if enforce_value: #Enforce that the value must match to be considered a correct key
                if enforce_value_true:
                    return True if dict_value == key_value_pair[1] else False
                else:
                    return True if dict_value != key_value_pair[1] else False
            else:
                return True
                
        else:
            return False
        
    #----------------------Methods Defining What to do with the matched key_value pair-------------------
    
    #Should all return a list[dict]
    @staticmethod
    def remove_recipe_dict_from_list(json_list_dict: list[dict],key_value_pair: tuple[str,str]) -> list[dict]:
        
        
        
        
        return new_json_list_dict
        
            
            
        
