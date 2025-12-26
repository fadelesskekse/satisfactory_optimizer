from .game_data_parser.json_parser import RecipeJsonParser


def main():
    recipe_loader = RecipeJsonParser()
    recipe_list_dict = recipe_loader.parse_json()
    
    for dicts in recipe_list_dict:
        
        if dicts.get("mDisplayName") == "Iron Ingot":
            print(dicts)
            break

  


if __name__ == "__main__":
    main()
