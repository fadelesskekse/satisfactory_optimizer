
# -----------Game Data Folders

BASE_DATA_DIRECTORY = "base_recipe_json_formulation/game_jsons/"


RECIPE_DIRECTORIES = BASE_DATA_DIRECTORY + "Recipes"
MACHINE_DIRECTORIES = BASE_DATA_DIRECTORY + "Machines/Factory"
PROGRESSION_DIRECTORIES = BASE_DATA_DIRECTORY + "Schematics"


# -----------Key Chains for JSON Parsing

RECIPE_KEY_LISTS = ["mIngredients",
                    "mProduct",
                    "mProducedIn",
                    "mManufacturingDuration"]

RECIPE_BASE_DICT_TYPE_KEY = "Recipe_"

#Key chains for base_recipes and alternate_recipes. The value at the end of these chains we need
#All chains are relative to the dictionary that is not ignored. 
#Look at the dictionary without the key-value pair of: "Type":"BlueprintGeneratedClass"


m_recipe_name_chain = ["Name"]

m_ingred_name_chain = ["mIngredients","ItemClass", "ObjectName"] # Value at ObjectName
m_ingred_amount_chain = ["mIngredients", "Amount"] # Value at Amount

m_product_name_chain = ["mProduct","ItemClass", "ObjectName"] # Value at ObjectName
m_product_amount_chain = ["mProduct", "Amount"] # Value at Amount

m_prod_in_chain = ["mProducedIn","AssetPathName"]

m_manufacturing_duration_chain = ["mManufacturingDuration"]



#Key chains for machines. The value at the end of these chains we need

m_power_consumption_chain = ["mPowerConsumption"]
m_machine_name_chain = ["mPowerInfo","ObjectName"]

