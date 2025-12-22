from common import schema as sc

class UserInterface:

    
    def __init__(self):
        
        self.user_inputs = {
            "targets": {},        # item_name -> target dict
            "inputs": {},         # item_name -> input dict
            "num_power_shards": None,
            "miner_mk": None,
            "machines_have": [],
            "tier": None,
        }

        self.test_user_input = {
            "targets": {
                "IronPlateReinforced": {
                    "qty": 20,
                    "weight": 10
                },
                "IronScrew": {
                    "qty": 1000,
                    "weight": 2
                }
            },
            "inputs": {
                "IronOre": {
                    "impure_node_qty": 2,
                    "normal_node_qty": 1,
                    "pure_node_qty": 0
                },
                "Coal": {
                    "impure_node_qty": 1,
                    "normal_node_qty": 1,
                    "pure_node_qty": 0
                }
            },
            "num_power_shards": 2,
            "miner_mk": 2,
            "machines_have": ["Assembler","Constructor", "Smelter", "MinerMk1", "MinerMk2", "GeneratorCoal","WaterPump"],
            "tier": 3,
        }
        
        
    
    def ask_user(self): #Add additional user_inputs here as needed

        self.ask_targets()
        self.ask_inputs()
        self.ask_num_power_shards()
        self.ask_miner_mk()
        self.ask_tier()
        self.ask_level()
        self.ask_machine_have()
        self.print_user_inputs()

    def ask_tier(self):
        self._ask_scalar(
            key="tier",
            prompt="Maximum Tier Available (1-9)",
            cast=int,
        )
        
        
    def ask_machine_have(self):
        
       machine_missing_list = self._ask_list(title = "Machines Have", example="Smelter, Constructor")
       self.machines_missing = machine_missing_list


    def print_user_inputs(self):
        print("\n=== USER INPUTS ===")
        for key, value in self.user_inputs.items():
            print(f"{key}: {value}")
    
    def ask_targets(self):
        self._ask_items(
            key_set=sc.TARGETS,
            title="Target",
            example="IronPlateReinforced, IronScrew",
        )

    def ask_inputs(self):
        self._ask_items(
            key_set=sc.INPUTS,
            title="Input",
            example="IronOre, CopperOre",
        )
        
    def ask_num_power_shards(self):
        self._ask_scalar(
            key="num_power_shards",
            prompt="Number of power shards",
            cast=int,
        )
    
    def ask_miner_mk(self):
        self._ask_scalar(
            key="miner_mk",
            prompt="Miner MK (1/2/3)",
            cast=int,
        )
        
    def build_relevant_items(self, _recipes, _items):
        """
        Build self.relevant_items using a pure upstream traversal.

        Rules:
        - Use produced_by ONLY (for all items)
        - No duplicate items
        - No duplicate recipes
        """

        # -----------------------------
        # Initialization
        # -----------------------------
        self.relevant_items = {}

        visited_items = set()
        visited_recipes = set()

        target_keys = set(self.user_inputs["targets"].keys())
        missing_targets = [t for t in target_keys if t not in _items]
        if missing_targets:
            raise KeyError(f"Target items not found in _items: {missing_targets}")
        horizon = set(target_keys)

        

        # -----------------------------
        # Upstream expansion
        # -----------------------------
        while horizon:

            item = horizon.pop()

            if item in visited_items:
                continue

            visited_items.add(item)

            # Initialize relevant_items entry
            if item not in self.relevant_items:
                self.relevant_items[item] = {
                    "produced_by": {}
                }

            # If item has no recipes (raw material), throw an error
            if item not in _items:
                raise KeyError(f"Item '{item}' not found in _items. This is a bug or missing data.")

            item_info = _items[item]

            # -----------------------------
            # produced_by ONLY
            # -----------------------------
            recipe_names = item_info["produced_by"]

            #print(f"\nExpanding item: {item}")
            #print("Produced by recipes:", recipe_names)

            for recipe_name in recipe_names:
                
                recipe = None
                for category in _recipes.values():
                    if recipe_name in category:
                        recipe = category[recipe_name]
                        break
                if recipe is None:
                    raise KeyError(f"Recipe '{recipe_name}' not found in any recipe category.")
                
                
                
                self.relevant_items[item]["produced_by"][recipe_name] = recipe

                # Only expand recipe once
                if recipe_name in visited_recipes:
                    continue

                visited_recipes.add(recipe_name)

                #print(f"  Using recipe: {recipe_name}")

                # -----------------------------
                # Add recipe ingredients upstream
                # -----------------------------
                for ing_item, _ in recipe["ingredients"]:
                    if ing_item not in visited_items:
                        horizon.add(ing_item)






    def _initialize_keys(self, name, key_set):
        
        keys = sc.SCHEMA[key_set]
  
        self.user_inputs[key_set][name] = {
            key: None for key in keys
        }
    
    def _ask_list(self, *, title=None, example=None):
        print(f"\n=== {title} SELECTION ===")
        print(f"Enter {title.lower()} item names separated by commas")
        print(f"Example: {example}")

        input_string = input(f"{title}: ").strip()
        return [word.strip() for word in input_string.split(',') if word.strip()]
        
        
    def _ask_keys(self, name, key_set):
        keys = sc.SCHEMA[key_set] #Either TARGETS or INPUTS
        entry = self.user_inputs[key_set][name]

        print(f"\n--- Configure {name} ({key_set}) ---")

        for key in keys:
            while True:
                raw = input(f"Enter value for '{key}': ").strip()

                if raw == "":
                    entry[key] = None
                    break

                try:
                    entry[key] = float(raw)
                    break
                except ValueError:
                    print("⚠️  Please enter a numeric value or leave blank.")
                    
    def _ask_items(self, *, key_set, title, example):
        print(f"\n=== {title} SELECTION ===")
        print(f"Enter {title.lower()} item names separated by commas")
        print(f"Example: {example}")

        while True:
            raw = input(f"{title}: ").strip()

            if raw == "":
                print("⚠️  Please enter at least one item.")
                continue

            names = [n.strip() for n in raw.split(",") if n.strip()]

            if not names:
                print("⚠️  Invalid input.")
                continue

            duplicates = {n for n in names if names.count(n) > 1}
            if duplicates:
                print(f"⚠️  Duplicate entries: {', '.join(duplicates)}")
                continue

            break

        for name in names:
            self._initialize_keys(name, key_set)
            self._ask_keys(name, key_set)
            
    def _ask_scalar(self, *, key, prompt, cast, allow_blank=False):
        while True:
            raw = input(f"{prompt}: ").strip()

            if raw == "":
                if allow_blank:
                    self.user_inputs[key] = None
                    return
                print("⚠️  Value required.")
                continue

            try:
                self.user_inputs[key] = cast(raw)
                return
            except ValueError:
                print("⚠️  Invalid value.")

# Test function for agent feature testing
def test_agent_feature():
    print("Agent feature test function executed.")
                