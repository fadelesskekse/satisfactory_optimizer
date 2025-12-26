import pytest

from common.list_dict_helpers import ListSiftAlgorithms


def test_add_key_value_pair_to_dict_and_append_list_dict_for_bad_key_enforce():
    
    test_dict = {"mProducedIn": "test_produced_in", "mIngredients":"test_ingredient"}
    test_list_dict: list[dict] = [test_dict.copy() for _ in range(2)]
    
    test_key_list = [("mProduced",None), ("mIngred",None)]
    test_bad_key_value_enforce: tuple[bool,bool] = (True,True) #First element shoudl be false for this function

    
    with pytest.raises(ValueError):
        ListSiftAlgorithms.add_key_value_pair_to_dict_and_append_list_dict(list_dict = test_list_dict,
                                                                           key_list = test_key_list,
                                                                           key_value_enforce= test_bad_key_value_enforce)