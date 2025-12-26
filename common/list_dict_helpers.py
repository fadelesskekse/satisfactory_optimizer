class ListSiftAlgorithms:
    @staticmethod
    def key_value_match(
        dict: dict,
        key_value_pair: tuple[str, str | None],
        key_value_enforce: tuple[bool, bool],
        # enforce_value: bool = False,
        # enforce_value_true: bool = True,
    ) -> bool:
        dict_value = dict.get(key_value_pair[0])

        if dict_value is not None:  # Then the key was found
            if key_value_enforce[
                0
            ]:  # Enforce that the value must match to be considered a correct key
                if key_value_enforce[1]:
                    return True if dict_value == key_value_pair[1] else False
                else:
                    return True if dict_value != key_value_pair[1] else False
            else:
                return True

        else:
            return False

    @staticmethod
    def corresponding_list_dict(
        list_dict: list[dict],
        key_list: tuple[str, str | None],
        corresponding_key: str,
        num_resp: int,
        key_value_enforce: tuple[bool, bool] = (True, True),
    ) -> list[dict]:
        temp_list_dict: list[dict] = []
        
        if key_value_enforce[0] == False:
            raise ValueError("For add_key_value_pair_to_dict_and_append_list_dict(), key_value_enforce[0] should always be True, it was False")
            

        ctr: int = 0

        for dicts in list_dict:
            if ListSiftAlgorithms.key_value_match(
                dict=dicts,
                key_value_pair=key_list,
                key_value_enforce=key_value_enforce,
            ):
                ctr += 1
                if ctr > num_resp:
                    raise ValueError(
                        f"There should only be {num_resp} of dicts with the exact matching key_value_pair"
                        f"We have exceeded this number by at least 1."
                    )

                temp_list_dict = dicts.get(corresponding_key)

        if temp_list_dict == None:
            raise ValueError(
                "Corresponding Key was not found in the key_matched dictionary."
            )

        if len(temp_list_dict) == 0:
            raise ValueError(
                "Output of corresponding_list_dict should be a list of dicts, it is empty."
                f"Type is {type(temp_list_dict)}"
            )

        if isinstance(temp_list_dict, list) and all(
            isinstance(item, dict) for item in temp_list_dict
        ):
            return temp_list_dict
        else:
            raise TypeError(
                f"Returned Value should be of Type list[dict], but it is not."
            )

    @staticmethod
    def add_key_value_pair_to_dict_and_append_list_dict(
        #Goal of this function is to add all relevant keys to a dictionary for a given type of item (recipe,raw_material,etc).
        #Thus key_value_enforce should always be (False, _) as we aren't trying to enforce a hard value match, but merely grab the
        #value and store it
        
        list_dict: list[dict],
        key_list: list[tuple[str, None]],
        key_value_enforce: tuple[bool, bool] = (False, True),
    ) -> list[dict]:
        temp_list_dict: list[dict] = []
        

        for dicts in list_dict:
            temp_dict: dict = {}

            for key in key_list:
                if ListSiftAlgorithms.key_value_match(
                    dict=dicts,
                    key_value_pair=key,
                    key_value_enforce=key_value_enforce,
                ):
                    temp_dict[key[0]] = dicts.get(key[0])

            temp_list_dict.append(temp_dict)

        if len(temp_list_dict) == 0:
            raise ValueError(
                "list_dict in add_key_value_pair_to_dict_and_append_list_dict() is an empty list. It should have dictionaries in it"
            )

        if isinstance(temp_list_dict, list) and all(
            isinstance(item, dict) for item in temp_list_dict
        ):
            return temp_list_dict

        else:
            raise TypeError(
                "list_dict in add_key_value_pair_to_dict_and_append_list_dict() is not a list of dicts"
            )
