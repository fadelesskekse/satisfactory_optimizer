import json
import glob
from pathlib import Path
import common as cm

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class SatisfactoryDataParser(BaseModel):
    """
    Parses UE-exported Satisfactory recipe JSON files into usable Python data.
    """

    def __init__(self):
        
        self.base_recipe_folder = Path(cm.BASE_RECIPE_FOLDER)
        self.alternate_recipe_folder = Path(cm.ALTERNATE_RECIPE_FOLDER)
        self.machine_folder = Path(cm.MACHINE_FOLDER)
        self.progression_folder = Path(cm.PROGRESSION_FOLDER)

        
        self._recipes = {"normal_recipes": {}, "alternate_recipes": {}, "raw_material_recipes": {}, "generator_recipes": {}}
        self._machines = {"normal_machines": {}, "raw_material_machines": {}, "generator_machines": {}}
        self._items = {}
    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def run_json_loader(self):
        
        self.load_all_machines()
        self.load_all_recipes()
        self.load_raw_material_recipes()
        self.load_generator_recipes()
        self.load_items()
    
    def prune_recipes_by_tier(self, tier):
        """
        Remove recipes that are gated behind a higher tier than the one provided.
        Only recipes unlocked by Schematic_X-Y.json where X <= tier are kept.
        """
        progression_folder = Path("Progression")
        allowed_schematics = set()
        # Collect all schematic files up to the given tier
        for schematic_file in progression_folder.glob("Schematic_*.json"):
            # Example filename: Schematic_4-3.json
            name = schematic_file.stem  # Schematic_4-3
            try:
                tier_num = int(name.split("_")[1].split("-")[0])
            except Exception:
                continue
            if tier_num <= tier:
                allowed_schematics.add(schematic_file)
                
        #print("Allowed Schematics for Tier", tier, ":", allowed_schematics)
                
        # Gather all allowed recipe names
        allowed_recipe_names = set()
        for schematic_path in allowed_schematics:
            try:
                with open(schematic_path, "r", encoding="utf-8") as f:
                    schematic_data = json.load(f)
            except Exception:
                continue

            # Find all dicts with a "Properties" key
            for obj in schematic_data:
                props = obj.get("Properties", {})
                mRecipes = props.get("mRecipes", [])
                for recipe_entry in mRecipes:
                    obj_name = recipe_entry.get("ObjectName", "")
                    # Clean: "BlueprintGeneratedClass'Recipe_JumpPadAdjustable_C'" -> JumpPadAdjustable
                    if obj_name.startswith("BlueprintGeneratedClass'") and obj_name.endswith("_C'"):
                        recipe_name = obj_name.split("'")[1]  # Recipe_JumpPadAdjustable_C
                        if recipe_name.startswith("Recipe_") and recipe_name.endswith("_C"):
                            recipe_name = recipe_name[len("Recipe_"):-2]  # JumpPadAdjustable
                            allowed_recipe_names.add(recipe_name)
                            
        print("Allowed Recipe Names for Tier", tier, ":", allowed_recipe_names)              
        # Now prune recipes in all categories
        #for category in self._recipes:
        to_remove = []
        for recipe_name, recipe in self._recipes["normal_recipes"].items():
            # recipe["name"] should match the cleaned name
            if recipe["name"] not in allowed_recipe_names:
                to_remove.append(recipe_name)
        for recipe_name in to_remove:
            print(f"Removing recipe: {recipe_name}")
            del self._recipes["normal_recipes"][recipe_name]
        
        
        #print("Allowed Recipe Names for Tier", tier, ":", allowed_recipe_names)
        
    def prune_recipes_by_machine(self, machines_have):
        """
        Remove all recipes that require machines not present in machines_have.
        machines_have: list of machine names the user has (e.g., ["Smelter", "Assembler"])
        recipes: dict of recipe categories, each containing dicts of recipes
        """
        from common import schema as sc

        # Collect all machine names (first element of each tuple) from MACHINE_NAMES
        all_machine_names = set()
        for machine_group in sc.MACHINE_NAMES.values():
            all_machine_names.update([t[0] for t in machine_group])

        # Find machines to remove (those in all_machine_names but not in machines_have)
        missing_machines = all_machine_names - set(machines_have)
        
        print("Missing Machines:", missing_machines)

        # Remove recipes that use missing machines
        for category, recipe_dict in self._recipes.items():
            to_remove = []
            for recipe_name, recipe in recipe_dict.items():
                # Assume each recipe has a 'machine' key indicating the machine used
                if 'machine' in recipe and recipe['machine'] in missing_machines:
                    to_remove.append(recipe_name)
            for recipe_name in to_remove:
                del recipe_dict[recipe_name]
        

    def load_generator_recipes(self):
        for generator in sc.MACHINE_NAMES["generator_machines"]:
            
            machine_recipe = self._machines["generator_machines"][generator[0]]
            
            ratio = machine_recipe.get("supplemental_to_power_ratio", 1)
            
            power_production = machine_recipe.get("power_production", 0)
            
            # Combine ingredients and auxillary_ingredients, assign qty 1 to each
            ingredients = []
            for ing in machine_recipe.get("ingredients", []):
                
                energy_content = sc.ENERGY_STORING_ITEMS[ing][0][1]
                #burn_rate = sc.ENERGY_STORING_ITEMS[ing][1][1]
                
                ingredients.append((ing, power_production*60/energy_content))
                
            for aux in machine_recipe.get("auxillary_ingredients", []):
                c_aux = power_production*ratio*60/1000
                ingredients.append((aux, c_aux))

            self._add_manual_recipe(
                recipe_name=generator[0],
                products=[("Power", power_production)],
                ingredients=ingredients,
                base_rate=1,
                machine=generator[0],
                recipe_category="generator_recipes"
            
            )
 
    
    def load_raw_material_recipes(self):
        self._add_water_recipe()
        self._add_miner_recipes()
        

    def _add_water_recipe(self):
        self._add_manual_recipe(
            recipe_name="Water",
            products=[("Water", sc.WATER_BASE_RATE)],
            ingredients=[("Power", self._machines["raw_material_machines"]["WaterPump"].get("power_consumption", 0))],
            base_rate = 1,
            machine="WaterPump",
            recipe_category="raw_material_recipes"
            
        )
        
    def add_power_to_miners_after_ui(self,miner_mk_ui):
        # Update only ore recipes (not Water) in raw_material_recipes
        miner_mk = miner_mk_ui
        print("Miner Mk selected:", miner_mk)
        power = self._machines["raw_material_machines"].get(miner_mk, {}).get("power_consumption", 0)
        
        print("Miner_mk:", self._machines["raw_material_machines"].get(miner_mk, {}))
        print("Power for", miner_mk, "is", power)
        for recipe_name, recipe in self._recipes["raw_material_recipes"].items():
            if recipe_name == "Water":
                continue
            # Determine the correct miner mk from the recipe's machine field
        
           # print("Power for", miner_mk, "is", power)
            
            recipe["machine"] = miner_mk
            # Update Power ingredient value if present
            for idx, ing in enumerate(recipe["ingredients"]):
                if ing[0] == "Power":
                
                    recipe["ingredients"][idx] = ("Power", power)
                   # print("Updated Power for recipe", recipe_name, "to", power)
                    break

    def _add_miner_recipes(self, miner_mk="MinerMk1"):
        for ore in sc.ORE_TYPES:
            for purity, pur_num in sc.INPUT_PURITY.items():
                recipe_name = f"{ore}_{purity}"
                
                self._add_manual_recipe(
                    recipe_name=recipe_name,
                    products=[(ore, 1)],
                    ingredients=[("Power",0)],
                    base_rate=pur_num,
                    machine=miner_mk,
                    recipe_category="raw_material_recipes" 
                )
                
    def _add_manual_recipe(self,*,recipe_name, ingredients=[], products=[], base_rate, machine, recipe_category):
        self._recipes[recipe_category][recipe_name] = {
            "name": recipe_name,
            "ingredients": ingredients,
            "products": products,
            "base_rate": base_rate,
            "machine": machine,
        }
        
        
                
    def _load_json(self, path: str | Path) -> list:
        """
        Load a JSON file and return its contents as a list of objects.
        """
        with open(path, "r") as f:
            data = json.load(f)
        return data

    def _load_recipe_json(self, path: str | Path) -> dict:
        """
        Load a single UE-exported Recipe JSON and extract usable info.
        """
        data = self._load_json(path)
        recipe_obj = next(obj for obj in data if "Properties" in obj)
        props = recipe_obj["Properties"]
        
            # Extract machine type from mProducedIn
        produced_in = props.get("mProducedIn", [])
        if produced_in and isinstance(produced_in, list):
            produced_in_path = produced_in[0].get("AssetPathName", "")
            # Example: "/Game/FactoryGame/Buildable/Factory/ManufacturerMk1/Build_ManufacturerMk1.Build_ManufacturerMk1_C"
            # Extract the machine name (e.g., "ManufacturerMk1")
            if produced_in_path:
                machine_code = produced_in_path.split("/")[-1].split(".")[0]
                # Remove 'Build_' prefix if present
                if machine_code.startswith("Build_"):
                    machine_code = machine_code[len("Build_"):]
                # Remove trailing '_C' if present
                if machine_code.endswith("_C"):
                    machine_code = machine_code[:-2]
                    
                if machine_code.endswith("Mk1"):
                    machine_code = machine_code[:-3]
                machine_type = machine_code
                
                #print("Machine Type for recipe", path, "is", machine_type)
            else:
                raise ValueError(f"Could not determine machine type from mProducedIn in recipe JSON: {path}")
        else:
            raise ValueError(f"Could not determine machine type from mProducedIn in recipe JSON: {path}")
                
        
        power_consumed = self._machines["normal_machines"].get(machine_type, {}).get("power_consumption", 0)
        

        products = [
            (
                self._clean_item_name(prod["ItemClass"]["ObjectName"]),
                prod["Amount"],
            )
            for prod in props.get("mProduct", [])
        ]

        ingredients = [
            (
                self._clean_item_name(ing["ItemClass"]["ObjectName"]),
                ing["Amount"],
            )
            for ing in props.get("mIngredients", [])
        ]
        
        
        
        duration = props.get("mManufactoringDuration", None)
        if duration is None:
            base_rate = 60
        else:
            base_rate = 60 / duration
            
        ingredients.append(("Power", power_consumed/base_rate))
            
        

        return {
            "name": products[0][0],         # product item name
            "ingredients": ingredients,     # [(item, amount), ...]
            "products": products,
            "base_rate": base_rate,
            "machine": machine_type,
            
        }

    def _load_machine_json(self, path: str | Path, machine_type) -> dict:
        """
        Load a machine JSON file and extract usable info for normal or generator machines.
        For generator machines, finds the object with Properties containing mPowerProduction.
        """

        def find_key_recursive(obj, key):
            if isinstance(obj, dict):
                if key in obj:
                    return obj
                for v in obj.values():
                    found = find_key_recursive(v, key)
                    if found:
                        return found
            elif isinstance(obj, list):
                for item in obj:
                    found = find_key_recursive(item, key)
                    if found:
                        return found
            return None

        data = self._load_json(path)
        result = {}
        if machine_type == "generator_machines":
            # Find any dict containing mPowerProduction
            props = find_key_recursive(data, "mPowerProduction")
            if not props:
                print("I am returning nothing")
                return {}
            result["power_production"] = props.get("mPowerProduction", None)
            # Only extract supplemental_to_power_ratio if mRequiresSupplementalResource is True

            if "mSupplementalToPowerRatio" in props:
                result["supplemental_to_power_ratio"] = props["mSupplementalToPowerRatio"]
            else:
                result["supplemental_to_power_ratio"] = None
            # Extract fuel classes (products)
            fuel_classes = props.get("mDefaultFuelClasses", [])
            ingredients = []
            for fuel in fuel_classes:
                asset_path = fuel.get("AssetPathName", "")
                if asset_path:
                    name = asset_path.split("/")[-1].split(".")[0]
                    # Remove 'Desc_' prefix if present
                    name = self._clean_item_name(name)
                    ingredients.append(name)
            result["ingredients"] = ingredients
            # Extract supplemental resource (ingredients)
            if props.get("mRequiresSupplementalResource", False):
                supp = props.get("mSupplementalResourceClass", {})
                supp_path = supp.get("ObjectPath", "")
                if supp_path:
                    supp_name = supp_path.split("/")[-1].split(".")[0]
                    # Remove 'Desc_' prefix if present
                    supp_name = self._clean_item_name(supp_name)
                    result["auxillary_ingredients"] = [supp_name]
                else:
                    result["auxillary_ingredients"] = []
            else:
                result["auxillary_ingredients"] = []
        else:
            # For normal machines, find any dict containing mPowerConsumption
            props = find_key_recursive(data, "mPowerConsumption")
            if not props:
                return {}
            result["power_consumption"] = props.get("mPowerConsumption", None)
        return result
        
       
    def load_items(self):
    
  
        for recipe_category, recipes in self._recipes.items(): #Access every recipe in _recipes
            
            for recipe, data in recipes.items():
            
                for producer, _ in data["products"]: #For every item listed in products for the given recipe we are looking at.
                    if producer not in self._items: #if this produced item form the given recipe is not already in _items, add it. 
                        self._items[producer] = {"produced_by": [], 
                                                "consumed_by": []} #Fill an item in _items with the name of the current item in producer, and assign it a value of an empty dict.
                    if data["name"] not in self._items[producer]["produced_by"]: #check if we will be adding this recipe to this item and the item alreayd has this recipe listed
                        self._items[producer]["produced_by"].append(data["name"]) #Assign the current recipe as the value for the key "produced_by" in the current item in producer.
                for consumer, _ in data["ingredients"]: #For every item listed in ingredients for the given recipe we are looking at.
                    if consumer not in self._items: #if this consumed item form the given recipe is not already in _items, add it. 
                        self._items[consumer] = {"produced_by": [], 
                                                "consumed_by": []} #Fill an item in _items with the name of the current item in consumer, and assign it a value of an empty dict.
                    if data["name"] not in self._items[consumer]["consumed_by"]: #check if we will be adding this recipe to this item and the item alreayd has this recipe listed
                        self._items[consumer]["consumed_by"].append(data["name"]) #Assign the current recipe as the value for the key "consumed_by" in the current item in consumer.

            # Check for duplicate items (should not be possible with dict keys, but let's check for logic errors)
            item_names = list(self._items.keys())
            if len(item_names) != len(set(item_names)):
                print("Warning: Duplicate items found in self._items!")

            # Check for repeated recipes in produced_by and consumed_by
            for item, data in self._items.items():
                produced_by = data["produced_by"]
                consumed_by = data["consumed_by"]
                if len(produced_by) != len(set(produced_by)):
                    print(f"Warning: Duplicate recipes in produced_by for item '{item}': {produced_by}")
                if len(consumed_by) != len(set(consumed_by)):
                    print(f"Warning: Duplicate recipes in consumed_by for item '{item}': {consumed_by}")
                    
            
                

    
    @staticmethod
    def _clean_item_name(objname: str) -> str:
        """
        Normalize Unreal ObjectName → clean item name
        Example:
            "BlueprintGeneratedClass'Desc_IronRod_C'" → "IronRod"
        """
        if "'" in objname:
            objname = objname.split("'")[1]

        if objname.startswith("Desc_"):
            objname = objname[len("Desc_"):]

        if objname.endswith("_C"):
            objname = objname[:-2]

        return objname

    def load_all_recipes(self) -> dict:
        """Load all recipes from folders listed in sc.MACHINE_RECIPE_NAMES into a single dict."""
        recipes = {}

        for folder_name in sc.MACHINE_RECIPE_NAMES:
            
            folder = self.base_recipe_folder / folder_name
           # power_consumed = self._machines["normal_machines"].get(folder_name, {}).get("power_consumption", 0)
            
            #print("Power Consumed for", folder_name, "is", power_consumed)
            
            for file in glob.glob(str(folder / "*.json")):
                #print("File:", file)
                recipe = self._load_recipe_json(file)
                recipes[recipe["name"]] = recipe

        self._recipes["normal_recipes"] = recipes
        
    def load_all_machines(self):
        """
        Loads all machine JSONs and fills self._machines with normal and generator machines.
        Expects sc.MACHINE_NAMES to be a dict where each key maps to a list of tuples: (machine_code_name, folder_name).
        Loads from base_folder/folder_name/ for both types.
        """
        for machine_type, machine_list in sc.MACHINE_NAMES.items():
            for machine_tuple in machine_list:
                machine_code_name = machine_tuple[0]
                folder_name = machine_tuple[1]
                # Prepend 'Build_' to the folder name
                machine_folder = self.base_machine_folder / folder_name
                #print("Machine Folder:", machine_folder)
                build_json = machine_folder / f"Build_{folder_name}.json"
                if build_json.exists():
                    files = [str(build_json)]
                else:
                    files = []
                for file in files:
                    
                    machine_data = self._load_machine_json(file, machine_type=machine_type)

                    self._machines[machine_type][machine_code_name] = machine_data


        


