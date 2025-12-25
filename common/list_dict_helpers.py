from list_dict_action import ListDictAction
from typing import Any


def key_value_match(
    dict: dict,
    key_value_pair: tuple[str, str | None],
    enforce_value: bool = False,
    enforce_value_true: bool = True,
) -> bool:
    dict_value = dict.get(key_value_pair[0])

    if dict_value is not None:  # Then the key was found
        if (
            enforce_value
        ):  # Enforce that the value must match to be considered a correct key
            if enforce_value_true:
                return True if dict_value == key_value_pair[1] else False
            else:
                return True if dict_value != key_value_pair[1] else False
        else:
            return True

    else:
        return False


def manipulate_list_dict(
    list_dict: list[dict],
    key_list: list[tuple[str, str | None]],
    action: ListDictAction,
    enforce_value: bool = False,
    enforce_value_true: bool = True,
) -> list[dict]:
    temp_list_dict: list[dict] = []
    
    for dicts in list_dict:

        for key in key_list:  # Key is a tuple of either (str,str) or (str,None)
            if key_value_match(dicts, key, enforce_value, enforce_value_true):
                action.params["relevant_dict"] = dicts
                action.params["relevant_key"] = key
                
                
                temp_list_dict = action.func()
                #temp_list_dict = action.handle_output()


    return temp_list_dict

    # ----------------------Methods Defining What to do with the matched key_value pair-------------------


def corresponding_list_dict(params: dict) -> list[dict]:
    
    dict = params.get("relevant_dict")
    corresponding_key_name = params.get("corresponding_key_name")
