from .game_data_parser.json_parser import RecipeJsonParser, MachineJsonParser, ExtractorJsonParser ,WaterJsonParser, SchematicJsonParser, GeneratorJsonParser


def main():
    recipe_loader = RecipeJsonParser()
    recipe_list_dict = recipe_loader.parse_json()
    
    machine_loader = MachineJsonParser()
    machine_list_dict = machine_loader.parse_json()
    
    extractor_loader = ExtractorJsonParser()
    extractor_list_dict = extractor_loader.parse_json()
    
    water_loader = WaterJsonParser()
    water_list_dict = water_loader.parse_json()
    
    schematic_loader = SchematicJsonParser()
    schematic_list_dict = schematic_loader.parse_json()
    
    generator_loader = GeneratorJsonParser()
    generator_list_dict = generator_loader.parse_json()
    
    #print(f"Recipe_list_dict: {recipe_list_dict}")
    #print(f"Machine_list_dict: {machine_list_dict}")
    #print(f"Extractor_list_dict: {extractor_list_dict}")
    #print(f"Water_list_dict: {water_list_dict}")
    #print(f"Schematic_list_dict: {schematic_list_dict[0]}")
    print(f"Generator_list_dict: {generator_list_dict[0]}")


if __name__ == "__main__":
    main()
