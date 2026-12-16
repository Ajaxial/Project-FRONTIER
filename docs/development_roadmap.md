# Development Roadmap

This roadmap describes the intended development sequence for Project FRONTIER. It is a guide, not a commitment to implement every long-term feature. The immediate priority is to build a small, understandable simulation and prove that its core systems work before expanding.

## Development approach

Development will proceed in small milestones. Each milestone should define what is expected, implement only what is needed, test normal and edge-case behaviour, record known limitations, and receive an explicit acceptance decision before dependent work begins.

A feature being implemented does not automatically mean it is complete.

The project should favour:
- Reliable, understandable systems over rapid feature growth.
- Small experiments that answer specific technical or design questions.
- Clear separation between simulation rules and presentation where practical.
- Regular testing and version-control commits.
- Documenting problems and limitations rather than hiding or building around them prematurely.

## Phase 1 — Technical foundations

**Goal:** Establish a simple development environment and a structure that supports learning and experimentation.

Planned work:
- Set up and verify the Python development environment on Windows.
- Establish the initial project structure.
- Use Git and the GitHub repository to track changes.
- Learn the basic workflow: edit, run, test, review, commit.
- Keep the first experiments text-based; graphics are not required.

**Exit criteria:**
- A small Python program can be run successfully.
- The project can be changed, run and committed to version control.
- The purpose of the initial files and folders is understood well enough to work with them.

## Phase 2 — Proof of concept: one iron production chain

**Goal:** Prove the basic production loop before adding markets, characters, graphics or a wider world.

Initial model:
- An iron mine produces iron ore over time.
- Storage holds a limited quantity of ore.
- A smelter consumes iron ore and fuel.
- The smelter produces iron ingots over time.
- Production is constrained by available inputs and output storage capacity.
- The simulation reports why production is stopped or limited.

**Expected behaviour and tests:**
1. The mine produces the expected amount of ore over a defined period.
2. Ore is stored correctly and storage capacity is respected.
3. The smelter consumes the required inputs when they are available.
4. The smelter produces the expected quantity of ingots over time.
5. Production stops or pauses when ore or fuel is unavailable.
6. Production stops or pauses when output storage is full.
7. Production resumes when the missing input or output space becomes available.
8. Repeated runs with the same starting conditions produce consistent results.
9. Inventory is not accidentally created, lost or duplicated during transfers and production.
10. Status messages make it possible to understand why a facility is operating or blocked.

**Exit criteria:**
- Normal production behaves as expected.
- Input shortages and full output storage are handled correctly.
- Inventory changes can be checked and accounted for.
- The simulation gives understandable reasons for blocked production.
- Test results, known limitations and any unresolved defects are recorded.
- The milestone is explicitly accepted before more economic systems are added.

## Phase 3 — Basic economic simulation

**Goal:** Introduce the smallest useful market around proven production systems.

Potential work:
- Represent resources and goods consistently.
- Add buyers and sellers.
- Introduce stock, supply, demand and prices.
- Allow businesses to buy inputs and sell outputs.
- Test shortages, surpluses and changing prices.

**Exit criteria:**
- Transactions correctly transfer goods and money.
- Businesses cannot buy goods they cannot afford or that are not available.
- Sellers cannot sell stock they do not possess.
- Market behaviour is understandable and repeatable under controlled tests.
- The effect of shortages and surpluses can be observed and explained.

This phase should build on the production proof of concept rather than replace it without a demonstrated reason.

## Phase 4 — Independent NPC businesses

**Goal:** Demonstrate that the economy can function without the player directing every action.

Potential work:
- Add a small number of independently operating businesses.
- Give each business a purpose, inventory, funds and production or trading needs.
- Allow businesses to make basic purchasing, production and selling decisions.
- Test competition, supply interruptions and business failure or inactivity.

**Exit criteria:**
- NPC businesses make decisions without requiring player commands.
- Their decisions follow understandable rules and constraints.
- Their activity creates observable effects in the market.
- A business responds sensibly when essential inputs are unavailable or funds run low.

## Phase 5 — Player-owned business and expansion

**Goal:** Allow the player to participate in the proven economy as an owner/operator.

Potential work:
- Represent player ownership and business finances.
- Allow the player to operate or manage a facility.
- Support buying and selling through the market.
- Introduce basic business costs and profitability.
- Test expansion and the consequences of committing resources.

**Exit criteria:**
- Player-owned operations use the same underlying economic rules as NPC businesses.
- Income, costs, stock and ownership are tracked correctly.
- The player can make meaningful decisions without bypassing the simulation.
- Expansion creates understandable benefits, costs and risks.

## Phase 6 — Transport and logistics

**Goal:** Make the movement of goods a real part of the economy.

Potential work:
- Add locations and transport links.
- Move goods between facilities and markets.
- Introduce transport capacity, travel time and operating costs.
- Handle delayed, interrupted or insufficient deliveries.
- Explore simple automated logistics only after manual movement works reliably.

**Exit criteria:**
- Goods arrive at the correct destination without duplication or loss.
- Capacity and travel constraints are respected.
- Production and trade respond correctly to delayed or missing deliveries.
- Logistics costs and bottlenecks can be observed.

## Phase 7 — Basic regional world and presentation

**Goal:** Present the functioning simulation in a way that makes its state and activity understandable.

Potential work:
- Create a simple regional view or map.
- Display facilities, routes, stocks and relevant business information.
- Provide useful management and inspection interfaces.
- Evaluate how much information should be visible at once.

The presentation technology and final visual style remain open to evaluation. The simulation should not become dependent on a graphical layer before its rules are proven.

**Exit criteria:**
- The player can understand where facilities are and what they are doing.
- Important economic and production information is accessible.
- The presentation accurately reflects the underlying simulation.

## Phase 8 — Player character and local gameplay

**Goal:** Introduce the embodied individual player into the established simulation.

Potential work:
- Add a player character and a simple local environment.
- Support movement and interaction with facilities or people.
- Connect personal activity to the same economic world.
- Add only the survival and personal systems needed for the first playable experience.

**Exit criteria:**
- Local actions have consistent effects on the wider simulation.
- The player can interact with the world without requiring a separate set of conflicting economic rules.
- Personal gameplay remains understandable and does not destabilise the simulation.

## Later development — Long-term possibilities

These are potential future areas, not promises or immediate tasks:
- More industries, resources and complex manufacturing chains.
- Research, technology and specialised production.
- Employees, organisations and delegated management.
- Larger regions and more advanced economic simulation.
- Vehicles, ships, shipyards and military production.
- Planetary, interplanetary and wider-universe simulation.
- Autonomous factions, corporations and large-scale strategic management.
- Deeper world events, environmental systems and configurable simulation settings.
- Save/load, long-term persistence and performance improvements as the simulation grows.

Each area should be considered only when the current foundations justify it. Long-term ambitions must not become a reason to overbuild the early prototype.

## Current development target

**Phase 1: Technical foundations is complete for the initial Python workflow.** Python and VS Code are installed and working, the project is cloned locally, and Git commits can be pushed to GitHub.

**Phase 2: the iron production proof of concept is now active.** The current Python prototype includes a generic inventory, mass and volume capacity checks, an iron smelting recipe, repeated production, an optional cycle limit, clear stop reasons, and a storage report.

The implemented smelter has been tested for normal production, a production-cycle limit, insufficient iron ore, insufficient fuel, and insufficient output storage. The tests confirm that a blocked cycle does not consume its inputs.

Phase 2 is not yet complete. The mine, production over time, resumption after a blockage is cleared, and broader repeatability/inventory-integrity tests remain to be implemented or verified. The current prototype uses manually supplied starting materials and discrete production cycles.

The first prototype deliberately excludes:
- A player character.
- Graphics, maps and movement.
- A market or money.
- NPC businesses or factions.
- Vehicles and transport networks.
- Research, combat and wider-world simulation.

Those features are not being abandoned. They are being held back until the smaller systems they depend on have been demonstrated to work.
