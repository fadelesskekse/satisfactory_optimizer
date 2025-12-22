

# ---------- Target keys ----------

TARGETS = "targets"

TARGET_QTY    = "qty"
TARGET_WEIGHT = "weight"


TARGET_KEYS = (
    TARGET_QTY,
    TARGET_WEIGHT,
)

# ---------- Input keys ----------
INPUTS = "inputs"

IMPURE = "impure"
NORMAL = "normal"
PURE = "pure"

INPUT_PURITY = {
    IMPURE: 30,
    NORMAL: 60,
    PURE: 120, 
}


INPUT_IMPURE_NODE_QTY = IMPURE + "_node_qty"
INPUT_NORMAL_NODE_QTY = NORMAL + "_node_qty"
INPUT_PURE_NODE_QTY = PURE + "_node_qty"


INPUT_KEYS = (
    INPUT_IMPURE_NODE_QTY,
    INPUT_NORMAL_NODE_QTY,
    INPUT_PURE_NODE_QTY
)

ORE_TYPES = (
    "OreIron",
    "OreGold", #caterium
    "OreCopper",
    "Coal",
    "SAM",
    "Stone", #limestone
    "OreUranium",
    "OreBauxite",
    "OreQuartz",
    "Sulfur",    
)

MINER_MK = {
    "MinerMk1": 1,
    "MinerMk2": 2,
    "MinerMk3": 4
}

WATER_BASE_RATE = 120  # units per minute


# Machine names and their corresponding power consumption (MW)
MACHINE_NAMES = { #All relevant machine names for ore/oil/water extraction, recipes, and power generation. 
    "normal_machines": [
        
    ("Smelter","SmelterMk1"),
    ("Constructor","ConstructorMk1"),
    ("Assembler","AssemblerMk1"),
    ("Manufacturer","ManufacturerMk1"),
    ("OilRefinery","OilRefinery"),
    ("Foundry","FoundryMk1"),
    ("Packager","Packager"),
    ("Blender","Blender"),

    ],
    
    "raw_material_machines": [
        ("MinerMk1","MinerMk1"),
        ("MinerMk2","MinerMk2"),
        ("MinerMk3","MinerMk3"),
        ("OilPump","OilPump"),
        ("WaterPump","WaterPump")
        
    ],
    
    "generator_machines": [
        
    ("GeneratorCoal","GeneratorCoal"),
    ("GeneratorFuel","GeneratorFuel"),
    #("GeneratorGeoThermal","GeneratorGeoThermal"),
    ("GeneratorNuclear","GeneratorNuclear")
    
    ]
    # Add more machines and their power consumption as needed
}

#Names that recipes explicitly use. 
MACHINE_RECIPE_NAMES = ["Smelter",
    "Constructor",
    "Assembler",
    "Manufacturer",
    "OilRefinery",
    "Foundry",
    "Packager",
    "Blender"
     ]

ENERGY_STORING_ITEMS = {
    "Coal" : [("energy_content", 300),
              ("burn_time",4),],
    
    "CompactedCoal" : [("energy_content", 630),
                       ("burn_time",8.4),],
    
    "PetroleumCoke" : [("energy_content", 180),
                       ("burn_time",2.4),],
    
    "LiquidFuel" : [("energy_content", 750),
              ("burn_time",10),],
    
    "LiquidTurboFuel" : [("energy_content", 2000),
                   ("burn_time",15),],
    
    "RocketFuel" : [("energy_content", 3600),
                   ("burn_time",14.4),],
    
    "LiquidBiofuel" : [("energy_content", 750),
                       ("burn_time",3),],
    
    "IonizedFuel": [("energy_content", 5000),
                    ("burn_time",20),],
    
    "NuclearFuelRod" : [("energy_content", 750000),
                        ("burn_time",300),],
    
    "PlutoniumFuelRod" : [("energy_content", 1500000),
                          ("burn_time",600),],
    
    "FicsoniumFuelRod" : [("energy_content", 150000),
                           ("burn_time",60),],
}
        
        
 

#---------- Schema ----------

SCHEMA = {
    TARGETS: TARGET_KEYS,
    INPUTS: INPUT_KEYS,
}