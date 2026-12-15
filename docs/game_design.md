# Project FRONTIER — Game Design Overview

**Document status:** Initial baseline  
**Project status:** Early concept and proof-of-concept development  
**Initial platform target:** Windows PC

## 1. Project overview

Project FRONTIER is a persistent-world life, industry and management sandbox. The player begins as an individual with limited resources and opportunities, then gradually builds a livelihood, acquires assets, establishes businesses and may eventually develop a large industrial organisation or faction-level power.

The world is intended to operate independently of the player. Non-player characters, businesses and factions have their own needs, resources, goals and limitations. The player participates in this world rather than being the centre around which it revolves.

The central design principle is:

> Build one coherent world where systems interact, rather than bolt together many separate games.

## 2. Core design pillars

### 2.1 A living, persistent world

The simulation should continue to make sense when the player is not directly involved. NPC businesses produce, buy, sell, compete, expand and struggle according to their circumstances. Factions and larger organisations should also pursue their own interests as the simulation grows.

The world should contain areas of differing prosperity and decline. It should not exist solely to provide opportunities or challenges for the player.

### 2.2 Progression from individual to organisation

The player remains an individual character throughout the intended experience. They begin with little influence and build capability over time through work, trade, ownership, investment, exploration and other chosen activities.

As the player's operations grow, they can employ people, own facilities, delegate routine work and manage increasingly complex organisations. Strategic interfaces should make larger operations manageable without requiring the player to personally approve every routine action.

### 2.3 An interconnected economy and industry

Resources, production, transport and markets should form connected systems. Businesses need inputs, have finite capacity and storage, and produce goods that other businesses or people may need.

The player may participate at different points in a supply chain: extracting raw materials, selling them to NPC businesses, processing them, manufacturing finished goods or operating the transport and infrastructure that connects those activities.

Ownership is not the only route to success. Supplying other organisations and becoming a dependable part of their economy can create influence and opportunity.

### 2.4 Player-directed specialisation

There should be no single required route to success. The player may focus on mining, manufacturing, logistics, commerce, research, infrastructure, military activity or a combination of these.

Combat and military expansion are optional activities, not mandatory progression gates. An industrial or commercial enterprise should be able to prosper without the player becoming a combat-focused character.

### 2.5 Scale without losing coherence

The intended world has several connected levels of activity:

- **Local:** The individual player, nearby facilities, work and direct interaction.
- **Regional:** Businesses, markets, transport networks, infrastructure and local organisations.
- **Planetary and interplanetary:** Larger resource networks, industry and movement between locations.
- **Wider universe:** Strategic-scale trade, factions, industrial networks and long-term simulation.

These are long-term directions, not requirements for the first prototype. Each layer should be introduced only when the smaller-scale systems work.

## 3. The player experience

The player starts as an ordinary individual in an already functioning society. They are not assumed to be wealthy, famous or uniquely important.

Early opportunities should be grounded and understandable. Over time, the player may earn money, acquire equipment, establish a business, employ staff, purchase or construct facilities, and expand into more complicated operations.

The player should retain the ability to personally visit and interact with places and people as their organisation grows. At the same time, management tools, delegation and automation should reduce routine micromanagement.

The intended balance is an individual identity combined with the ability to operate at organisational and strategic scales.

## 4. Economy and NPC organisations

The economy is intended to be a mixed economy containing independently operated NPC businesses alongside player-owned businesses.

NPC organisations should have practical constraints, including factors such as:

- Available money and access to finance.
- Input resources, stock and storage capacity.
- Production capacity and operating costs.
- Demand for their products and services.
- Access to workers, transport and infrastructure.
- Competition, shortages and changing market conditions.

Businesses should buy goods because they have a use or need for them, not simply to create artificial sales for the player. They should be able to encounter shortages, reduce or stop production, change suppliers, compete and potentially expand or decline.

The player should be able to become a supplier, customer, competitor, owner or business partner within this economy.

## 5. Industry, production and logistics

Production should be based on connected processes. Facilities consume inputs and time to create outputs. Storage, transport, fuel, labour, operating costs and availability of materials can all affect whether production is possible and profitable.

The long-term vision includes extraction, refining, component manufacture, complex industrial chains, shipbuilding and large networks of facilities. A sufficiently developed player organisation may eventually produce a wide range of its own requirements, but doing so should demand substantial resources, planning and logistics.

Transport is a core connection between the parts of the economy. Goods must be moved between extraction sites, factories, storage, markets and customers. Logistics should become more important as the player's operations expand.

## 6. Setting and presentation

The intended setting is grounded and broadly based on recognisable real-world or near-future technology, economics and behaviour. The project is not currently designed around fantasy, magic, aliens or implausibly advanced technology.

The preferred presentation is information-rich and map-driven, taking inspiration from strategy and simulation games. Clarity of information and communicating what is happening in the world are more important than highly detailed graphics.

A simple local view may eventually support direct character interaction, while regional and larger scales may use maps, management screens and strategic interfaces. The exact visual approach remains open until the simulation prototypes demonstrate what the game needs to communicate.

## 7. Difficulty and simulation settings

Difficulty should not rely on one global slider. Important systems should be configurable independently so players can shape the kind of experience they want.

Potential settings include:

- Hunger and thirst.
- Equipment deterioration and maintenance.
- Resource availability and regeneration.
- Production efficiency and operating costs.
- Economic volatility and market behaviour.
- NPC autonomy and competition.
- Financial consequences.
- Environmental hazards and injury severity.
- Construction and research times.

The exact settings and their ranges will be established during development. They are not part of the first proof of concept.

## 8. Development approach and current boundaries

Project FRONTIER is a large long-term undertaking. Development will proceed through small, testable proofs of concept rather than attempting to build the entire world at once.

The first technical work will focus on a small production simulation. The initial experiment will contain an iron mine, storage and a smelter. The mine produces ore; the smelter consumes ore and fuel over time to produce iron ingots. Storage limits and missing inputs should affect production, and the simulation should explain why production is blocked.

This first experiment does not require a player character, graphics, a map, a market or a large world simulation.

The early development priorities are:

1. Establish a reliable technical foundation.
2. Prove basic resources, storage and timed production.
3. Introduce a simple economy and independent NPC businesses.
4. Introduce player ownership and expansion.
5. Develop transport and logistics.
6. Add a basic graphical regional world.
7. Develop the individual player experience and larger management tools.

Wider regions, advanced industry, ships, planets and a galaxy-scale simulation remain long-term possibilities. They should not expand the initial prototype's scope.

## 9. Technical direction

The first simulation experiments are expected to use Python, allowing the underlying rules to be tested without first building a graphical game.

Godot is a leading candidate for the eventual Windows game presentation, but the final technology choices remain subject to what is learned from the prototypes.

Where practical, simulation rules should be kept separate from presentation. This should make it easier to test the economy and production systems independently of graphics.

## 10. Open questions

Some design details are intentionally unresolved because they depend on the eventual simulation timescale or on evidence from prototypes. These include:

- How character ageing, lifespan and possible succession should work.
- The exact structure and scale of the world.
- The final visual and interaction model.
- The final engine and technical architecture.

These questions should not delay the first production proof of concept. They can be revisited when they become relevant to a concrete development decision.
