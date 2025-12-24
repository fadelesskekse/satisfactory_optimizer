from .game_data_parser.json_parser import RecipeJsonParser

def main():
    
    recipe_loader = RecipeJsonParser()
    
    recipe_loader.parse_all_jsons()

    






if __name__ == "__main__":
    
    main()