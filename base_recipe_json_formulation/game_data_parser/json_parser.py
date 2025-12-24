#I need to load various game json files, and search for specific key value pairs in each json. 
# Those key-value pair key names and values are dependent on what type of json file it is.
    # For example, "base_recipes" and "alternate_recipes" have different key name and values needed for extraction
    #Than the key values that are needed from "machines"
    
#I have 3 types of json files I need to parse
 # 1. base_recipes and alternate_recipes
        # a. mProducedIn
        # b. mIngredients
        # c. mProduct
        
        
 # 2. machines
        # a. mPowerConsumption
        
 # 3. progression
 
        # a. mRecipes
        # b. mTechTier
        
#Each of these key names have several different sub dictionaries that we actually need to access the values from.
 #For example, mProduct ultimately has a key with a value of ObjectName that we need to access the value from 
 #I will assume that the json files are all strucutured similarly to each other in their respective groups.
 
 #I will define specific key_chains for each item I need:
    
#Key chains for base_recipes and alternate_recipes
 
    #["mIngredients", "ItemClass", "ObjectName"] -> Value at ObjectName
    #["mIngredients", "Amount"] -> Value at Amount
    
    #["mProduct","ItemClass", "ObjectName"] -> Value at ObjectName
    #["mProduct", "Amount"] -> Value at Amount
    
import json

from abc import ABC, abstractmethod
from pathlib import Path
from ..common import RECIPE_DIRECTORIES, RECIPE_KEY_LISTS, RECIPE_BASE_DICT_TYPE_KEY


#Finish key_list and base_dict_type_key implementation
#Check working
#check solid
#add commit

#SOLID PRINCIPLES:

# S: Single Responsibility Principle
    #Each class should have a single job or responsbility.
    

#O: Open/Closed Principle:
    #Classes should be open to extension but closed to modification.
    #In order to extend the functionality of your class, you should not
    #have to change the existing definition of the class. Instead, design
    #using inheritance such that you can append new subclasses to create new behavior
    #instead of changing the already made class.
    
    
#L: Liskov Substitution Principle
    #Subclasses should be able to substitute for their parent classes without any issues emerging from doing so.
    #In otherwords, don't override functionatliy in your base class in a way that break your system if you substituted your 
    #subclass in place of your base class. #Think of a subclass square with def setwidth{self.set_width = self.set_height = a}.
    #Now think of using square.setwidth in replace of rectangle.setwidth in a system that expects rectangle behavior, this
    #subclass is breaks the functionality of the sytem if it expects rectangle behavior.
    
#I: Interface Segregation Principle
    #Opt for many specific interfaces over one combined interface. 
    
#D: Dependency Inversion Principle
    #Your classes should depend on abstraction classes, not concrete ones. 
    

class json_parser(ABC):
    
    def __init__(self, base_dir: Path, key_list: list[str], base_dict_type_key: str):  
        self.base_dir: Path = base_dir
        self.key_list: list[str] = key_list
        self.base_dict_type_key: str = base_dict_type_key
        self.json_list: list[dict] = []

    @abstractmethod
    def run_json_parser(self, key_list: list[str], base_dict_type_key: str):
        pass
    
    def open_load_json(self,json_file: Path):
        
        with open(json_file, "r", encoding="utf-8") as f:
            
                loaded_json: list[dict] = json.load(f)
                
                if not isinstance(loaded_json, list) or not all(isinstance(item, dict) for item in loaded_json):
                    print("I failed")
                    raise TypeError(
                        f"Expected a list of dictionaries from game file {json_file},"
                        f"Either the loaded_json is not a list, or not all items are dictionaries in that list. ")
       
                self.json_list: list[dict] = loaded_json
               
         
    def parse_all_jsons(self):
        
        for json_file in self.base_dir.rglob("*.json"):
        
            self.open_load_json(json_file)
            self.run_json_parser()

    

class recipe_json_parser(json_parser):
    
    def __init__(self): 
        super().__init__(Path(RECIPE_DIRECTORIES),
                         RECIPE_KEY_LISTS,
                         RECIPE_BASE_DICT_TYPE_KEY,
        )
    
        
    def run_json_parser(self):
        
        json_list = self.json_list
        
       # print(f"Json_list: {json_list}")
       
            
            
        
        
        

