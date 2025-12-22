from user_interface.user_interface import UserInterface
from satisfactory_data_parser.satisfactory_data_parser import SatisfactoryDataParser
import common.schema as sc

def main():
    
    test_input = True
    
    satis_data = SatisfactoryDataParser("machines","recipes")
    satis_data.run_json_loader() #Load All recipes
    

        
    ui = UserInterface()
    
    if not test_input:
        ui.ask_user()
    else:
        ui.user_inputs = ui.test_user_input
        ui.print_user_inputs()

    satis_data.prune_recipes_by_machine(ui.user_inputs["machines_have"]) #Prune recipes based on machines available
    satis_data.prune_recipes_by_tier(ui.user_inputs["tier"])
    
    #satis_data.prune_recipes_by_input(ui.user_inputs["inputs"]) #Prune recipes based on user selected inputs
   
    miner_mk_value = ui.user_inputs["miner_mk"]
    miner_mk_str = f"MinerMk{miner_mk_value}"
    
    satis_data.add_power_to_miners_after_ui(miner_mk_str)
    
    print("\n=== Normal Recipes ===")
    for name, recipe in satis_data._recipes["normal_recipes"].items():
        print(f"  - {name} (Machine: {recipe.get('machine', 'Unknown')})")

    print("\n=== Raw Material Recipes ===")
    for name, recipe in satis_data._recipes["raw_material_recipes"].items():
        print(f"  - {name} (Machine: {recipe.get('machine', 'Unknown')})")

    print("\n=== Generator Recipes ===")
    for name, recipe in satis_data._recipes["generator_recipes"].items():
        print(f"  - {name} (Machine: {recipe.get('machine', 'Unknown')})")


    
    #ui.build_relevant_items(satis_data._recipes,satis_data._items)
    
    
    #print("=== RELEVANT ITEMS ===")
    #print(ui.relevant_items)    
    


    
     
    
    
    

if __name__ == "__main__":
    main()