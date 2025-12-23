from base_recipe_json_formulation.game_data_parser.satisfactory_data_parser import recipe_json_parser

def main():
    
    recipe_loader = recipe_json_parser()
    
    recipe_loader.parse_all_jsons()
    






if __name__ == "__main__":
    
    main()