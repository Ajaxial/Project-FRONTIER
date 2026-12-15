## Development principle: Prove before expanding

A system is not considered complete merely because its code has been written or its basic functionality appears to work.

Before expanding, replacing or building additional systems on top of an existing one, we must demonstrate that the current implementation behaves as intended, or sufficiently close to its intended behaviour.

Each development milestone should have:

1. **Defined expectations** — What should the system do?
2. **Practical testing** — Does it behave correctly under normal conditions?
3. **Edge-case testing** — What happens when inputs are missing, resources are exhausted, or unexpected conditions occur?
4. **Known limitations** — What doesn't work yet, and why?
5. **Acceptance decision** — Is the system reliable enough to become a foundation for the next stage?

Unresolved problems should be documented rather than ignored.

Development should prioritise reliability and understanding over the speed of adding features. We should avoid building additional complexity on top of systems whose behaviour is not yet understood or sufficiently reliable.

**Core rule: Prove that it works before building upon it.**

## Storage and material representation

Storage should be generic rather than implemented as a separate bespoke system for every individual product.

- An inventory should be able to contain multiple material types.
- Storage facilities should have configurable material acceptance rules. These may allow a category of materials (such as ores or ingots), selected individual materials, or a single dedicated material.
- A storage facility should enforce shared capacity limits across all accepted contents.
- Materials should eventually have physical properties, including mass and volume.
- Storage capacity should eventually account for both maximum mass (kg or tonnes) and maximum occupied volume (m³).
- A material should be prevented from entering storage if it is not accepted or if doing so would exceed either capacity limit.

The simulation should use consistent internal units and present convenient units to the player where appropriate. The exact implementation and material data model will be established during the storage/inventory prototype.

This principle is intended to prevent every new resource or product from requiring a new bespoke inventory implementation, and to support later logistics, transport and facility design.

The first prototype does not need advanced physical simulation. Basic, explicit material properties and capacity calculations are sufficient when this system is introduced.
