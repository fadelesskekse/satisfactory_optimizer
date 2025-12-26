BASE_DATA_DIRECTORY = "base_recipe_json_formulation/game_jsons/"

RECIPE_DICT_IDENT_KEY_VALUE = (
    "NativeClass",
    "/Script/CoreUObject.Class'/Script/FactoryGame.FGRecipe'",
)

RECIPE_DICT_KEY = "Classes"

RECIPE_KEY_LISTS = [
    ("ClassName", None),
    ("mIngredients", None),
    ("mProduct", None),
    ("mProducedIn", None),
    ("mManufacturingDuration", None),
]

MACHINE_DICT_IDENT_KEY_VALUE = (
    "NativeClass",
    "/Script/CoreUObject.Class'/Script/FactoryGame.FGBuildableManufacturer'",
)

MACHINE_DICT_KEY = "Classes"

MACHINE_KEY_LISTS = [
    ("ClassName", None),
    ("mPowerConsumption", None),
]

EXTRACTOR_DICT_IDENT_KEY_VALUE = (
    "NativeClass",
    "/Script/CoreUObject.Class'/Script/FactoryGame.FGBuildableResourceExtractor'",
)

EXTRACTOR_DICT_KEY = "Classes"

EXTRACTOR_KEY_LISTS = [
    ("ClassName", None),
    ("mPowerConsumption", None),
    ("mExtractCycleTime", None),
    ("mItemsPerCycle", None),
]



WATER_DICT_IDENT_KEY_VALUE = (
    "NativeClass",
    "/Script/CoreUObject.Class'/Script/FactoryGame.FGBuildableWaterPump'",
)

WATER_DICT_KEY = "Classes"

WATER_KEY_LISTS = [
    ("ClassName", None),
    ("mPowerConsumption", None),
    ("mExtractCycleTime", None),
    ("mItemsPerCycle", None),
]

SCHEMATIC_DICT_IDENT_KEY_VALUE = (
    "NativeClass","/Script/CoreUObject.Class'/Script/FactoryGame.FGSchematic'",
)

SCHEMATIC_DICT_KEY = "Classes"

SCHEMATIC_KEY_LISTS = [
    ("ClassName", None),
    ("mTechTier", None),
    ("mUnlocks", None),
]

GENERATOR_DICT_IDENT_KEY_VALUE = (
    "NativeClass", "/Script/CoreUObject.Class'/Script/FactoryGame.FGBuildableGeneratorFuel'",
)

GENERATOR_DICT_KEY = "Classes"

GENERATOR_KEY_LISTS = [
    ("ClassName", None),
    ("mFuel", None),
    ("mRequiresSupplementalResource", None),
    ("mSupplementalLoadAmount", None),
    ("mSupplementalToPowerRatio", None),
    ("mPowerProduction", None),
]




# Key chains for base_recipes and alternate_recipes. The value at the end of these chains we need
# All chains are relative to the dictionary that is not ignored.
# Look at the dictionary without the key-value pair of: "Type":"BlueprintGeneratedClass"


m_recipe_name_chain = ["Name"]

m_ingred_name_chain = ["mIngredients", "ItemClass", "ObjectName"]  # Value at ObjectName
m_ingred_amount_chain = ["mIngredients", "Amount"]  # Value at Amount

m_product_name_chain = ["mProduct", "ItemClass", "ObjectName"]  # Value at ObjectName
m_product_amount_chain = ["mProduct", "Amount"]  # Value at Amount

m_prod_in_chain = ["mProducedIn", "AssetPathName"]

m_manufacturing_duration_chain = ["mManufacturingDuration"]


# Key chains for machines. The value at the end of these chains we need

m_power_consumption_chain = ["mPowerConsumption"]
m_machine_name_chain = ["mPowerInfo", "ObjectName"]
