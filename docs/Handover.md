# PROJECT FRONTIER
## Development Handover Document

**Document purpose:** Transfer project knowledge, design decisions, technical progress and development priorities into a fresh conversation.

**Current status:** Active development  
**Primary development environment:** Windows PC  
**Current playable prototype:** Godot 4.8 Stable  
**Original simulation prototype:** Python

---

# 1. Project Overview

Project FRONTIER is a long-term personal game development project focused on creating a grounded, persistent-world life, industry and management sandbox.

The central design philosophy is:

**Build one coherent world where systems interact, rather than bolt together many separate games.**

The player begins as an ordinary individual with limited resources and gradually develops their position in the world.

Over time, they may become:
- An independent operator.
- A business owner.
- An industrialist.
- A logistics or manufacturing organisation.
- A corporation.
- Potentially a major economic or military power.

The world must continue to exist and evolve independently of the player. The player is part of the world, not its centre.

The project is intended to be developed gradually, with a strong emphasis on proving systems work before expanding them.

# 2. Design Vision

## 2.1 Main inspirations

The project draws inspiration from several games:

- **X4: Foundations** — individual player perspective, ownership, autonomous factions, trade, production and logistics.
- **Aurora 4X** — large-scale simulation, detailed systems, strategic interfaces and long-term planning.
- **Distant Worlds** — an independently evolving universe and autonomous factions.
- **Factorio** — interconnected production chains, extraction and automation.
- **Captain of Industry** — industrial infrastructure and resource processing.
- **Kenshi** — grounded progression and a world that does not revolve around the player.
- **Cataclysm: Dark Days Ahead** — survival and systemic interaction.
- **Starsector** — economic and strategic freedom.
- **Dwarf Fortress** — simulation depth and emergent gameplay, demonstrating that sophisticated graphics are not essential for compelling gameplay.
- **Wayfallen** — particularly the appeal of a large galaxy and resource exploitation.

These are inspirations rather than instructions to reproduce any individual game.

## 2.2 Player identity

The player remains an individual character throughout the experience.

The intended progression is:
1. Start as an individual.
2. Earn money and acquire resources.
3. Establish an independent operation.
4. Employ others and acquire facilities.
5. Expand into larger businesses and organisations.
6. Delegate routine tasks and manage operations through strategic interfaces.
7. Potentially establish a major corporation or industrial power.

The player should retain the ability to visit and interact with facilities personally, even when managing much larger organisations.

The game should not turn into a conventional empire-management game where the individual player disappears.

## 2.3 Economic simulation

The world will contain independent NPC businesses and factions.

They should have:
- Production requirements.
- Resource requirements.
- Financial constraints.
- Inventory and storage.
- Production capacity.
- Customers and suppliers.
- Expansion and contraction.
- Competition.

Businesses should purchase goods because they actually need them, rather than simply existing as static shops.

The player should be able to compete with NPC businesses, supply them, become their customer or establish entirely new industries.

## 2.4 Industrial progression

The intended industrial progression could eventually include:

- Resource extraction.
- Refining.
- Manufacturing.
- Warehousing.
- Transport and logistics.
- Construction.
- Shipbuilding.
- Infrastructure.
- Large-scale industrial networks.

For example, the player might begin by mining iron ore and selling it to an NPC refinery. Later, they could build their own refinery, supply workshops, construct a manufacturing business and eventually operate an interconnected industrial network.

There should be no artificial requirement to become a military power. Economic and industrial specialisation must remain viable.

## 2.5 World and setting

The intended setting is grounded and based on recognisable real-world or near-future technology, economics and behaviour.

The world should:
- Be persistent.
- Function independently of the player.
- Contain prosperous and declining areas.
- Have autonomous organisations.
- Allow economic competition.
- Support gradual player progression.

The broader world structure is envisioned as several connected layers:

1. Local and personal gameplay.
2. Regional economic and organisational simulation.
3. Planetary and interplanetary systems.
4. Wider-universe strategic simulation.

These are long-term ambitions, not current development requirements.

## 2.6 Visual presentation

The preferred approach is a hybrid of physical gameplay and information-rich management interfaces.

The user particularly likes the strategic presentation of Aurora 4X and Distant Worlds.

Current direction:
- Simple top-down 2D for the local environment.
- Clear, readable buildings and surroundings.
- More abstract and information-rich maps for larger strategic layers.
- Management interfaces integrated with the physical game world.

Visual fidelity is secondary to simulation depth, usability and meaningful gameplay.

The initial target platform is Windows PC.

# 3. Development Philosophy

These principles are important and should guide all future work.

## 3.1 Prove before expanding

A system is not complete simply because code has been written or something appears to work.

Before building additional systems on top of an existing one:
- Define what it should do.
- Test normal operation.
- Test edge cases.
- Identify limitations.
- Confirm that it behaves as intended.
- Document unresolved problems.

**Core rule: Prove that it works before building upon it.**

## 3.2 Scope control

The broad game vision has been explored sufficiently.

The project has moved beyond the initial scope-definition stage and into practical development.

Do not repeatedly reopen major design questions or introduce large new systems without a clear reason.

Long-term ideas can be documented without implementing them.

## 3.3 Development pace

The user prefers a calm, incremental approach.

Development should be:
- Collaborative.
- Understandable.
- Honest.
- Incremental.
- Enjoyable.

The user has no previous programming knowledge but is enthusiastic about learning.

When introducing code:
- Explain unfamiliar concepts briefly.
- Include useful comments.
- Make small changes.
- Test regularly.
- Avoid overwhelming code dumps.
- Explain mistakes honestly.

The user contributes through design decisions, testing, observations and learning. They retain final design authority.

Occasional small debugging exercises are welcome later, once the user has developed sufficient familiarity with the code.

# 4. Technical Architecture

## 4.1 Python simulation

Python was selected for the initial simulation experiments.

The purpose is to test the underlying economic and production logic without first needing a graphical game.

Python is a prototyping tool and is not necessarily the language that will be used for the finished game.

The existing Python work must be preserved.

## 4.2 Godot prototype

Godot is being used for a separate playable concept prototype.

Current version: **Godot 4.8 Stable**

The prototype is intended to demonstrate how the physical world, buildings, player interactions and management interfaces might fit together.

It is not a replacement for the Python simulation.

The two development strands should remain separate unless a deliberate integration decision is made later.

## 4.3 Data and persistence

Initial data definitions can use JSON.

SQLite may become useful when more substantial persistence is required.

Simulation logic should remain reasonably separate from graphical presentation wherever practical.

# 5. Python Prototype — Existing Progress

The Python prototype began with a small iron production experiment.

The central chain is:

1. Iron ore is available in storage.
2. Fuel is available in storage.
3. A smelter consumes ore and fuel.
4. Production takes time.
5. Iron ingots are produced.
6. Storage tracks the resulting inventory.

The clean working script includes:

- A simulation clock named `simulation_time`.
- A smelter state dictionary.
- Running/idle state.
- Elapsed production time.
- Production duration.
- A `MATERIALS` dictionary.
- Generic storage inventories.
- Accepted material categories.
- Mass and volume capacity calculations.
- Functions for adding and removing materials.
- Storage display functions.
- `start_smelting_cycle(storage)`.
- `update_smelter(storage, seconds)`.
- A `main()` test routine.

The current test uses:
- 100 iron ore.
- 50 fuel.
- 10 iron ore consumed per production cycle.
- 5 fuel consumed per production cycle.
- 6 iron ingots produced.
- 600 seconds of production time.

The user confirmed the following successful output:

| Material/state | Result |
|---|---:|
| Initial iron ore | 100 |
| Initial fuel | 50 |
| Initial mass | 150 kg |
| Initial volume | 0.0900 m³ |
| Remaining iron ore | 90 |
| Remaining fuel | 45 |
| Produced iron ingots | 6 |
| Final mass | 141 kg |
| Final volume | 0.0818 m³ |
| Simulation time | 600 seconds |
| Smelter state | Idle |

The material values are placeholders for testing rather than final real-world values.

## 5.1 Storage design decisions

The storage system should be generic.

It should eventually support:
- Multiple material types in one inventory.
- Configurable acceptance rules.
- Material categories.
- Selected individual materials.
- Dedicated material storage.
- Shared capacity limits.

Storage should account for both:
- Maximum mass, measured internally in kilograms.
- Maximum occupied volume, measured internally in cubic metres.

Materials should be rejected if they are not accepted or would exceed either limit.

## 5.2 Physical material properties

The user wants real-world values wherever practical.

Agreed principles:
- Use realistic mass, density and volume values where reliable data exists.
- Use sensible approximations when exact data is unavailable.
- Preserve calculation precision internally.
- Round for display rather than rounding every intermediate calculation.
- Document assumptions and approximations.
- Distinguish solid density, bulk density and liquid density.

For example, a cubic metre of solid iron is not equivalent to a cubic metre of loose iron ore.

Future implementation may use Python `Decimal` where decimal-sensitive calculations justify it.

Storage capacity balancing is not an immediate priority. Realistic material properties and sound foundations matter more at this stage.

# 6. GitHub and Development Files

The GitHub repository is:

**Ajaxial/Project-FRONTIER**

Repository:
https://github.com/Ajaxial/Project-FRONTIER

It is private and uses the `main` branch.

The local Windows working directory is:

`C:\Users\rober\Desktop\Project-FRONTIER`

The user has Git installed and working through PowerShell and the VS Code terminal.

Basic workflow:

```powershell
git status
git add src
git commit -m "Describe the change"
git push
```

If documentation is changed directly on GitHub, the user should pull those changes before committing further local work:

```powershell
git pull
```

The user has confirmed that local files and the GitHub repository were synchronised after the latest documentation changes.

## 6.1 Documentation files

- `docs/game_design.md`
- `docs/development_roadmap.md`
- `docs/design_decisions.md`

The design decisions document includes the agreed principles for generic storage and production/inventory integrity.

The roadmap has been updated to show the initial technical foundations as completed and the basic economy/production simulation as active.

# 7. Godot Prototype — Current Development

This is the currently active development strand.

## 7.1 Project setup

Godot 4.8 Stable is installed.

Project name:

**Project FRONTIER - Prototype 0.1**

Suggested project directory:

`Desktop/Project-FRONTIER-Godot`

The Godot project is separate from the Python repository.

The user created these folders:

```text
scenes
scripts
assets
ui
data
```

The renderer selected was Compatibility.

## 7.2 World scene

Created:

`res://scenes/world.tscn`

Root node:

`World (Node2D)`

The world currently contains:
- Ground.
- MainRoad.
- Player.
- Multiple building instances.

The ground and road are currently temporary `ColorRect` nodes.

The ground is approximately 1280 × 720 pixels, positioned at (-640, -360).

The road is approximately 1280 × 120 pixels, positioned at (-640, -60).

These are temporary proof-of-concept visuals and can be replaced with more appropriate world graphics later.

## 7.3 Player scene

Created:

`res://scenes/player.tscn`

Scene structure:

```text
Player (CharacterBody2D)
├── Sprite2D
└── CollisionShape2D
```

The player has a `CircleShape2D` collision shape with an approximate radius of 10 pixels.

The player script is:

`res://scripts/player.gd`

Current script:

```gdscript
extends CharacterBody2D

# Movement speed measured in pixels per second.
@export var movement_speed: float = 180.0


func _physics_process(_delta: float) -> void:
    # Read the player's directional input.
    var direction := Input.get_vector(
        "move_left",
        "move_right",
        "move_up",
        "move_down"
    )

    # Apply movement speed.
    velocity = direction * movement_speed

    # Move the character while respecting collisions.
    move_and_slide()


func _draw() -> void:
    # Draw a temporary character representation.
    draw_circle(Vector2.ZERO, 10.0, Color.CORNFLOWER_BLUE)

    # Draw a small facing indicator.
    draw_circle(Vector2(0, -4), 3.0, Color.WHITE)
```

The player uses WASD controls.

Input Map actions:

| Action | Key |
|---|---|
| `move_up` | W |
| `move_down` | S |
| `move_left` | A |
| `move_right` | D |

The player moves correctly.

Diagonal movement has been tested and works as expected because `Input.get_vector()` normalises the input vector.

## 7.4 Building scene

A reusable building scene has been created:

`res://scenes/building.tscn`

Scene structure:

```text
Building (StaticBody2D)
├── BuildingVisual (ColorRect)
└── CollisionShape2D
```

Building visual:
- Position: (-40, -30).
- Size: 80 × 60 pixels.
- Initial colour: approximately `#88765C`.

Collision:
- Shape: `RectangleShape2D`.
- Size: 80 × 60 pixels.
- Collision shape centred at the building root.

The building has been instanced into the world multiple times.

The user has added two additional buildings and changed their colours.

All buildings retain collision.

## 7.5 Collision configuration

Collision initially did not work, but this was resolved.

The user located the Collision section in the Inspector on the root nodes.

Current basic configuration:

- Building root: `StaticBody2D`.
- Player root: `CharacterBody2D`.
- Both use collision layer 1 and collision mask 1.
- The player has its own collision shape.
- The building has its own collision shape.

The user has tested the buildings and confirmed that the player cannot walk through them.

**This milestone is complete.**

## 7.6 Building interaction (Completed)

Proximity-based building interaction has been implemented and tested inside the reusable `res://scenes/building.tscn` scene.

- **Input Map:** Added `interact` action bound to the **E** key.
- **Added nodes in `building.tscn`:**
  - `InteractionArea` (`Area2D`) with a larger `CollisionShape2D` detecting the player on collision mask 1.
  - `InteractPrompt` (`Label`) displaying `Press E to interact` above the building when the player is in range.
  - `InfoLayer` (`CanvasLayer`) → `InfoPanel` (`PanelContainer`) → `VBoxContainer` containing `NameLabel`, `TypeLabel`, `DescriptionLabel`, and `CloseButton`.
- **Script:** `res://scripts/building.gd` attached to `Building`.
  - Uses `@export` variables (`building_name`, `building_type`, `building_description`) so each building instance in `world.tscn` can display unique details from the Inspector.
  - Connects `body_entered`, `body_exited`, and `CloseButton.pressed` in code inside `_ready()`.
  - Toggles the info panel via `_unhandled_input()` when `interact` is pressed in range, and auto-closes when the player walks away.

**Note for later:** Each building currently holds its own `InfoLayer` panel for simplicity. When scaling up, refactor this into a single shared UI panel in `world.tscn` driven by signals.

---

# 8. Current Prototype Status (Updated)

The Godot prototype currently demonstrates:

- A basic top-down world with ground, road, and controllable player (WASD + normalised diagonal movement).
- Reusable building scenes with multiple instances, custom colours, and working player/building collision.
- Proximity detection via `Area2D` and a floating `Press E to interact` prompt.
- Per-building `@export` metadata displayed in an interactive info panel (`E` to toggle, `Close` button, auto-close on exit).

**This milestone is complete.**

---

# 9. Immediate Next Development Task

Choose one small next step before adding larger systems:

- **Option A — Shared HUD refactor:** Move the building info panel out of individual `building.tscn` instances into a single shared UI node in `world.tscn`, driven by signals.
- **Option B — Basic building storage/data:** Add a simple inventory dictionary to buildings so the info panel can display stored materials alongside name, type, and description.

# 8. Current Prototype Status

The Godot prototype currently demonstrates:

- A basic top-down world.
- A controllable player.
- WASD movement.
- Normalised diagonal movement.
- A simple ground and road.
- Reusable building scenes.
- Multiple building instances.
- Different building colours.
- Working player/building collision.

The prototype is still deliberately simple.

There is no functioning economy, inventory, business management or building interaction system in Godot yet.

The next development milestone is to introduce the first interaction between the player and a building.

# 9. Immediate Next Development Task

## First building interaction

The proposed next feature is intentionally small.

The player should be able to approach a building and interact with it.

Expected behaviour:

1. The player walks towards a building.
2. When close enough, an interaction prompt appears.
3. The prompt indicates that E can be pressed.
4. Pressing E opens a small information panel.
5. The panel identifies the building.

This will establish the first connection between the physical world and the management interface.

## Suggested implementation sequence

Do not implement everything in one large change.

### Step 1 — Detect proximity

Introduce an interaction detection area around a building.

Possible approach:
- Add an `Area2D` to the building.
- Add a `CollisionShape2D` to define the interaction range.
- Configure the area to detect the player.
- Test whether the player enters and exits the area.

### Step 2 — Show an interaction prompt

Display a small prompt when the player is close enough.

For example:

`Press E to interact`

The prompt should disappear when the player moves away.

### Step 3 — Add the interaction input

Create an Input Map action such as:

`interact`

Bind it to E.

Only allow interaction when the player is within range.

### Step 4 — Display building information

Open a simple UI panel containing:
- Building name.
- Building type.
- A short description.
- A close button or equivalent input.

For the first test, the information can be temporary and hardcoded.

### Step 5 — Test and prove the system

Test:
- Approaching a building.
- Moving away.
- Entering and leaving the interaction area repeatedly.
- Interacting while in range.
- Attempting interaction outside range.
- Closing the panel.
- Interacting with more than one building.

Only after this works reliably should more sophisticated building functionality be considered.

# 10. Longer-Term Prototype Direction

The Godot prototype is intended to become a small playable concept demonstrating how FRONTIER might feel.

The initial target is approximately 20–30 minutes of playable experimentation.

Potential eventual features include:

- A small rural industrial settlement.
- A player character.
- Buildings with different functions.
- Basic interaction.
- Building information panels.
- Inventory and storage displays.
- A simple production facility.
- A small market or trading interface.
- A basic economic simulation.
- A connection between the physical world and management interfaces.

These are future possibilities, not instructions to implement everything immediately.

The prototype should remain small enough that its systems can be understood and tested.

# 11. Important Deferred Decisions

Some subjects have been discussed but deliberately left unresolved.

These should not be forced into the current prototype.

## Character ageing and succession

The user is unsure whether the player should age, have an extended lifespan or eventually pass control to an heir.

Possible approaches include:
- No meaningful ageing.
- Configurable ageing.
- Succession through descendants.
- An organisational legacy that persists after the original character's death.

This decision can wait until the actual game timescale is better understood.

## Advanced world simulation

Large-scale planetary and galactic simulation is a long-term ambition.

It is not part of the current proof of concept.

## Advanced logistics

The eventual game may need sophisticated transport networks, vehicles, routing and autonomous logistics.

The current prototype does not need a complete logistics simulation.

## Advanced graphics

The current top-down visuals are placeholders.

Do not spend significant time on artwork or visual polish while core interaction and simulation systems remain unproven.

# 12. Working Agreement for Future Development

The assistant continuing this project should follow these guidelines:

1. Treat the existing design decisions and completed work as established context.
2. Do not restart the scope-definition process.
3. Do not replace the Python prototype with Godot.
4. Preserve the separation between the Python simulation and Godot concept prototype.
5. Work in small, understandable steps.
6. Explain unfamiliar Godot and programming concepts.
7. Include helpful comments in code.
8. Give clear instructions for where code belongs and how to configure Godot nodes.
9. Test each milestone before introducing another.
10. Be honest about mistakes and uncertainty.
11. Avoid unnecessary complexity and scope creep.
12. Allow the user to make final design decisions.

The user is enthusiastic about learning programming, but does not yet have programming experience. Explanations should be accessible without being patronising.

The user prefers a calm, leisurely development pace and explicitly understands that this is a marathon rather than a sprint.

# 13. Handover Summary

**The project is active and progressing.**

The initial Python iron production experiment is working and should be preserved.

The separate Godot prototype is now operational at a basic level:
- Player movement works.
- The world is visible.
- Multiple reusable buildings are present.
- Different building appearances work.
- Collision is functioning.

The next immediate task is to build a simple proximity-based building interaction system, beginning with detecting when the player approaches a building.

The guiding principle remains:

**Build carefully. Test properly. Understand what has been built. Then expand.**

Project FRONTIER is intended to become a large, interconnected simulation, but it will be built one proven system at a time.
