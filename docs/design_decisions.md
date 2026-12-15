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
