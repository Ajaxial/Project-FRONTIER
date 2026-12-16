
# Project FRONTIER
# Main entry point for our simulation.


# --------------------------------------------------
# MATERIAL DEFINITIONS
# --------------------------------------------------

# This catalogue describes the materials in our world.
# Physical values are illustrative placeholders for now.
# We will replace them with researched real-world values later.

MATERIALS = {
    "iron_ore": {
        "name": "Iron Ore",
        "category": "ore",
        "mass_per_unit_kg": 1.0,
        "volume_per_unit_m3": 0.0004
    },

    "fuel": {
        "name": "Fuel",
        "category": "fuel",
        "mass_per_unit_kg": 1.0,
        "volume_per_unit_m3": 0.001
    },

    "iron_ingot": {
        "name": "Iron Ingot",
        "category": "ingot",
        "mass_per_unit_kg": 1.0,
        "volume_per_unit_m3": 0.00013
    }
}


# --------------------------------------------------
# STORAGE DEFINITIONS
# --------------------------------------------------

# One storage facility can hold multiple material types.
# It has shared mass and volume limits.

storage = {
    "inventory": {},

    "accepted_categories": ["ore", "fuel", "ingot"],

    "maximum_mass_kg": 1000,
    "maximum_volume_m3": 0.5
}


# --------------------------------------------------
# STORAGE CALCULATIONS
# --------------------------------------------------

def calculate_storage_usage(storage):
    """Calculate the total mass and volume currently stored."""

    total_mass = 0
    total_volume = 0

    # Examine every material currently in storage.
    for material_id, quantity in storage["inventory"].items():

        material = MATERIALS[material_id]

        total_mass += quantity * material["mass_per_unit_kg"]
        total_volume += quantity * material["volume_per_unit_m3"]

    return total_mass, total_volume


# --------------------------------------------------
# ADD MATERIAL TO STORAGE
# --------------------------------------------------


def can_add_material(storage, material_id, quantity):
    """Check whether material can fit without changing inventory."""

    if material_id not in MATERIALS:
        return False

    if quantity <= 0:
        return False

    material = MATERIALS[material_id]

    if material["category"] not in storage["accepted_categories"]:
        return False

    additional_mass = quantity * material["mass_per_unit_kg"]
    additional_volume = quantity * material["volume_per_unit_m3"]

    current_mass, current_volume = calculate_storage_usage(storage)

    if current_mass + additional_mass > storage["maximum_mass_kg"]:
        return False

    if current_volume + additional_volume > storage["maximum_volume_m3"]:
        return False

    return True


def add_material(storage, material_id, quantity):
    """Add material if acceptance rules and capacities allow it."""

    # Check that the material exists.
    if material_id not in MATERIALS:
        print("Storage rejected: unknown material.")
        return False

    # Check that the quantity is valid.
    if quantity <= 0:
        print("Storage rejected: quantity must be positive.")
        return False

    material = MATERIALS[material_id]

    # Check whether this storage accepts the material category.
    if material["category"] not in storage["accepted_categories"]:
        print("Storage rejected: material category not accepted.")
        return False

    # Calculate the additional mass and volume.
    additional_mass = quantity * material["mass_per_unit_kg"]
    additional_volume = quantity * material["volume_per_unit_m3"]

    current_mass, current_volume = calculate_storage_usage(storage)

    # Check both storage capacity limits.
    if current_mass + additional_mass > storage["maximum_mass_kg"]:
        print("Storage rejected: mass capacity exceeded.")
        return False

    if current_volume + additional_volume > storage["maximum_volume_m3"]:
        print("Storage rejected: volume capacity exceeded.")
        return False

    # Add the material to the inventory.
    current_quantity = storage["inventory"].get(material_id, 0)
    storage["inventory"][material_id] = current_quantity + quantity

    return True


# --------------------------------------------------
# REMOVE MATERIAL FROM STORAGE
# --------------------------------------------------

def remove_material(storage, material_id, quantity):
    """Remove material if sufficient stock is available."""

    current_quantity = storage["inventory"].get(material_id, 0)

    if quantity <= 0:
        print("Removal rejected: quantity must be positive.")
        return False

    if current_quantity < quantity:
        print("Removal rejected: insufficient stock.")
        return False

    # Calculate the remaining quantity.
    remaining_quantity = current_quantity - quantity

    if remaining_quantity == 0:
        # Remove empty inventory entries.
        del storage["inventory"][material_id]
    else:
        storage["inventory"][material_id] = remaining_quantity

    return True


# --------------------------------------------------
# SMELTER PRODUCTION
# --------------------------------------------------

def run_smelting_cycle(storage):
    """Attempt one complete iron smelting cycle."""

    # Define the recipe.
    ore_required = 10
    fuel_required = 5
    ingots_produced = 6

    inventory = storage["inventory"]

    # Check whether enough iron ore is available.
    if inventory.get("iron_ore", 0) < ore_required:
        print("Smelting blocked: insufficient iron ore.")
        return "insufficient_iron_ore"

    # Check whether enough fuel is available.
    if inventory.get("fuel", 0) < fuel_required:
        print("Smelting blocked: insufficient fuel.")
        return "insufficient_fuel"

    # Check whether the finished ingots can fit in storage.
    if not can_add_material(storage, "iron_ingot", ingots_produced):
        print("Smelting blocked: insufficient output storage.")
        return "output_storage_full"

    # All checks passed. Consume the required inputs.
    remove_material(storage, "iron_ore", ore_required)
    remove_material(storage, "fuel", fuel_required)

    # Store the finished iron ingots.
    add_material(storage, "iron_ingot", ingots_produced)

    print("Smelting successful: produced 6 iron ingots.")

    return "success"


# --------------------------------------------------
# DISPLAY STORAGE CONTENTS
# --------------------------------------------------

def display_storage(storage):
    """Display inventory and remaining storage capacity."""

    total_mass, total_volume = calculate_storage_usage(storage)

    print()
    print("STORAGE INVENTORY")
    print("-----------------")

    if not storage["inventory"]:
        print("Storage is empty.")

    # Display each stored material.
    for material_id, quantity in storage["inventory"].items():

        material = MATERIALS[material_id]

        print(f"{material['name']}: {quantity} units")

    print()
    print(
        f"Total mass: {total_mass:.2f} / "
        f"{storage['maximum_mass_kg']:.2f} kg"
    )

    print(
        f"Total volume: {total_volume:.4f} / "
        f"{storage['maximum_volume_m3']:.4f} m3"
    )


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():
    """Start the FRONTIER program."""

    print("================================")
    print("       PROJECT FRONTIER")
    print("================================")

    print()
    print("Initialising storage facility...")

    # Add our starting resources.
    add_material(storage, "iron_ore", 100)
    add_material(storage, "fuel", 50)
    
    # Run repeated smelting cycles.
    run_smelter(storage, maximum_cycles=15)

    # Display the final storage contents and remaining capacity.
    display_storage(storage)

    

# --------------------------------------------------
# REPEATED SMELTER PRODUCTION
# --------------------------------------------------

def run_smelter(storage, maximum_cycles=None):
    """Run smelting cycles until blocked or the cycle limit is reached."""

    stop_reason = None

    production_cycles = 0

    print()
    print("Starting smelter...")

    # Keep running while we have not reached the production limit.
    while maximum_cycles is None or production_cycles < maximum_cycles:

        # Attempt one production cycle and collect its result.
        result = run_smelting_cycle(storage)

        # Stop if the production cycle was unsuccessful.
        if result != "success":
            stop_reason = result
            break

        # Count the successful production cycle.
        production_cycles += 1
    else:
        # The loop finished naturally because the cycle limit was reached.
        stop_reason = "production_limit_reached"

    print()
    print("SMELTER REPORT")
    print("--------------")
    print(f"Completed production cycles: {production_cycles}")
    print(f"Total iron ingots produced: {production_cycles * 6}")

    # Explain why production stopped.
    # Translate the internal status into a readable report.
    if stop_reason == "production_limit_reached":
        print("Smelter stopped: production limit reached.")
    elif stop_reason == "insufficient_iron_ore":
        print("Smelter stopped: insufficient iron ore.")
    elif stop_reason == "insufficient_fuel":
        print("Smelter stopped: insufficient fuel.")
    elif stop_reason == "output_storage_full":
        print("Smelter stopped: output storage full.")



# Run the program when this file is executed directly.
if __name__ == "__main__":
    main()
