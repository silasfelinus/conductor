# Alchemy Lab: design brief

Owner design, 2026-12-30 PT, kept whole in sections 1 to 13. Section 14 is the delivery standard set at registration, and section 15 what has been settled since. Tasks: roadmap.yaml. Master issue: [kind_robots#8065](https://github.com/silasfelinus/kind_robots/issues/8065).

> Everything begins with four little globes. Everything else is waiting to be discovered.

A persistent, atmospheric discovery game within Kind Universe, combining the addictive experimentation of Little Alchemy with the physical satisfaction of a fully interactive witch's laboratory. Part puzzle game, part collectible museum, part magical playground. The laboratory itself becomes a monument to the player's discoveries.

## 1. Art direction and environment

A moody, richly furnished laboratory with gothic architecture, dark wood, antique brass, candlelight, stained glass and creeping vegetation. Somewhere between a witch's cottage and an eccentric natural history museum. The room features:

- A large interactive witch's cauldron at its center.
- Dedicated shelving with 300 permanent globe locations.
- A magical workbench for selecting ingredients.
- An alchemist's grimoire containing discovered recipes.
- An enchanted lectern displaying progress and achievements.
- Animated environmental details, bubbling potions, drifting smoke, floating candles and occasional supernatural visitors.
- Original moody music, incorporating celesta, strings, dulcimer, ambient whispers and gentle percussion.

As discoveries accumulate, the laboratory becomes increasingly colorful, luminous and alive.

## 2. The collectible globes

Every discovered element has a standardized collectible globe containing its own miniature world: a readable title plaque, transparent glass, a decorative base, a unique interior and optional animation, lighting and sound. Fire flickers. Planets rotate. Jellyfish swim. Civilization might contain an entire miniature city. A black hole bends the light around itself.

The globes are toys as much as ingredients. Players can pick them up, rotate them, shake them, throw them and smash them. Broken globes magically regenerate on their shelves. No discovery can be permanently destroyed.

The globe shell and pedestal are reusable assets with individually generated interiors. There should be no need for 300 separately modeled glass containers.

## 3. Core gameplay loop

Fire + Water, combined in the cauldron, makes Steam: a new discovery, added to the collection. The player begins with Earth, Air, Fire and Water. Every subsequent discovery requires exactly two previously unlocked ingredients.

In VR, players physically take globes from their shelves and drop them into the cauldron, where the glass shatters and releases its contents. The cauldron reacts with a short magical transformation sequence. In non-VR, players click or drag two ingredients into the cauldron, and the same discovery animations play.

- Ingredient order does not matter.
- Combining an element with itself is permitted.
- Ingredients are never permanently consumed.
- Failed combinations produce amusing reactions without penalties.
- Previously successful combinations remain repeatable.
- Every discovery automatically saves to the user's account.
- No energy systems, timers or artificial progression barriers.

## 4. The 300-element collection

Ten themed shelving sections of thirty keep the collection manageable both spatially and intellectually.

| Collection | Example discoveries |
| --- | --- |
| Primordial Elements | Fire, steam, lightning, plasma |
| Earth & Cosmos | Mountains, oceans, planets, black holes |
| Flora & Fungi | Trees, mushrooms, flowers, forests |
| Fauna | Fish, cats, octopuses, dinosaurs |
| Civilization | Humans, villages, cities, libraries |
| Invention | Wheels, engines, computers, robots |
| Mind & Culture | Dreams, music, stories, philosophy |
| Magic & Mythology | Witches, dragons, unicorns, ghosts |
| Pop Culture & Absurdity | Internet cats, space wizards, killer rabbits |
| Cosmic Secrets | Time travel, paradoxes, multiverses |

The progression gradually moves from intuitive natural phenomena to imaginative associations and increasingly ridiculous cultural references.

## 5. Recipes

Illustrative: Fire + Water = Steam, Earth + Water = Mud, Air + Water = Cloud, Fire + Earth = Lava, Lava + Water = Stone, Stone + Air = Sand, Sand + Fire = Glass, Cloud + Water = Rain. The final graph is deliberately authored and automatically tested for reachability.

Alternative sensible recipes are allowed. If two different combinations logically produce the same result, the game should reward both rather than punish creative thinking.

## 6. The riddle system

Every undiscovered globe location contains an engraved riddle instead of its title. This gives players direction without requiring them to blindly test tens of thousands of combinations. His examples:

- Steam: "I am born when the thirsty meet the burning, and rise where neither can follow."
- Glass: "Give the desert a furnace, and I shall let you see through stone."
- Dragon: "Give a reptile the hunger of a furnace, and kingdoms shall fear its wings."
- Internet Cat: "I have whiskers, no occupation, and millions of strangers know my face."
- Buttered Cat: "One always lands upon its feet. The other falls butter-side down. Together, physics resigns."

An optional hint system offers three levels of assistance: the category of one ingredient, the identity of one ingredient, and finally the full recipe. Riddles are available from the physical shelf, the grimoire and an accessible text interface.

## 7. Making 300 globes manageable in VR

Ten shelving alcoves surround the central cauldron, each containing five rows of six globes. The room has enough space for the complete collection to exist simultaneously, but players shouldn't have to walk across it every time they want an ingredient. A magical summoning system solves that:

- Search for any unlocked globe using the grimoire or tablet.
- Summon a temporary copy directly into your hand.
- Favorite frequently used ingredients.
- Access recently discovered and recently used elements.
- Teleport directly to any collection section.

For Quest performance, distant globes can use simplified meshes or baked imagery. Nearby or held globes upgrade to detailed animated representations. Glass rendering and particle effects need particular attention.

## 8. Art and mesh generation pipeline

| Asset type | Initial implementation | Final implementation |
| --- | --- | --- |
| Globe shell and base | Blender reusable model | Shared optimized mesh |
| Element interiors | Generated illustrations | Individual 3D representations |
| Fire, steam, lightning | Procedural effects | Enhanced animated effects |
| Plants and animals | Image billboards | Meshy or existing meshes |
| Complex concepts | Illustrated dioramas | Custom miniature scenes |
| Shelves and furniture | Modular Blender assets | Detailed reusable environment |
| Cauldron | Basic interactive mesh | Animated hero asset |

All 300 element illustrations come before any attempt at 300 meshes. Many elements can share existing Kind Robots and Holodeck assets. Others, particularly water, fire, lightning, time and gravity, benefit more from procedural effects than Meshy generation. Each element has its own asset manifest so that artwork can be upgraded independently without affecting recipes, achievements or saved progress.

## 9. Achievements

| Achievement | Requirement |
| --- | --- |
| First Spark | Discover your first element |
| Apprentice | Discover 25 elements |
| Cauldron Connoisseur | Discover 100 elements |
| Philosopher's Stone | Discover 200 elements |
| Master of Matter | Discover all 300 elements |
| Breaking Bad | Smash 50 globes |
| Nine Lives | Discover every feline element |
| Witch, Please | Complete Magic & Mythology |
| Thanks for All the Fish | Discover 42 |
| Mad Scientist | Attempt 100 unsuccessful recipes |
| Elementary, My Dear | Complete Primordial Elements |
| No Spoilers | Discover 50 elements without using optional hints |

Achievements use the existing Kind Robots achievement infrastructure and appear on the user's dashboard.

## 10. Secrets and environmental storytelling

The laboratory rewards curiosity beyond the recipe system. A completed collection could animate its shelving alcove. Discovering celestial objects gradually fills the ceiling with constellations. Unlocking animals attracts magical familiars. Discovering music introduces additional instruments into the soundtrack.

Other possibilities include a secret chamber behind a bookshelf, a portrait that changes when nobody is looking, a miniature universe inside a globe, a philosopher's stone that temporarily turns furniture into gold, and a final discovery that reveals something about the laboratory's mysterious original owner. None of these should require discovering recipes outside the core two-ingredient rule.

## 11. Technical architecture

A dedicated project roadmap, with infrastructure shared between Kind Robots and Holodeck.

| System | Responsibility |
| --- | --- |
| Element registry | Stable IDs, names, categories, riddles and assets |
| Recipe engine | Deterministic, order-independent combinations |
| Discovery graph | Progression dependencies and reachability validation |
| User persistence | Unlocks, recipes, hints, favorites and statistics |
| Asset registry | Illustration, mesh, animation and audio references |
| Kind Robots | Browser gameplay and Play navigation |
| Holodeck | Physical laboratory, VR interactions and tablet navigation |
| Achievements | Shared account-level progression |

The same recipe engine and server-side discovery records serve both platforms. A player can discover an element on their phone, put on their Quest, and find its globe waiting on the shelf.

Accessibility is built in from the beginning: keyboard-only play, visible focus, screen-reader announcements, readable contrast, reduced motion, seated VR and alternatives to physical throwing.

## 12. Development roadmap

1. **Foundation:** Conductor roadmap, shared schemas, recipe engine, persistence and automated graph validation.
2. **The complete collection:** 300 elements, their recipes, categories, riddles, hints and Easter eggs.
3. **Browser game:** playable non-VR laboratory, cauldron, ingredient selection, collection, grimoire and autosave.
4. **Illustration production:** consistent artwork for all 300 elements, and the asset manifest.
5. **Holodeck laboratory:** the physical room, ten shelving sections, interactive cauldron, globe handling and regeneration.
6. **Navigation and achievements:** Kind Robots Play entry, Holodeck room entry, tablet navigation, dashboard achievements and cross-platform synchronization.
7. **3D asset upgrades:** reuse existing meshes, create procedural elements and progressively generate unique miniature models.
8. **Atmosphere and secrets:** music, environmental animations, magical transformations, secret interactions and collection completion effects.
9. **Polish and release:** recipe playtesting, accessibility audit, Quest performance, persistence verification and cross-platform testing.

## 13. Potential future expansions

The architecture should accommodate expansion without requiring it for the initial release: prehistoric life, cryptids, world mythology, science fiction, musical instruments and dedicated Kind Universe references. A cooperative multiplayer laboratory would be particularly entertaining, with two people experimenting together while retaining their own permanent discoveries.

The initial scope stays firmly at 300 elements. The quality of the recipes, riddles, artwork and physical interactions matters more than the sheer size of the collection.

**The defining feature is the physical collection.** Most alchemy games reward discovery with another icon in a menu. Ours rewards it with another magical object that permanently inhabits a world the player can actually visit.

## 14. Delivery standard

- One Project joined by conductorSlug, Holodeck room and tablet or front-end navigation, shared saves, account isolation, settings with a confirmed reset, optional skins and an accessible tutorial, quests, grimoire and scrapbook of all 300 places, a cosmetic alchemist identity, collection completion rewards and secrets. Collection milestones and completion reveals stand in for story endings.
- Asynchronous cooperative discovery with friends, resumable sessions and notifications, with a CPU helper where it fits. No artificial competitive mode.
- Original generated raster illustration per element before mesh upgrades. Asset ids independent of recipes. No SVG art. No paid generation without approval.
- Original moody rights-safe music, volume, mute and reduced motion. Quest-friendly LOD, culling, bounded physics and a budget for transparent glass.
- Keyboard-only play, visible focus, WCAG 4.5:1 body contrast, screen reader, phone, tablet and desktop layouts, save synchronization, real asset decode and a complete playthrough before the playtest handoff. Physical-device observations that are unavailable stay marked as unverified.
- Release, publication and deployment are separate owner-authorized actions, not implied by this roadmap or by playtest readiness.

## 15. Settled since

- **Rules and catalog:** kind_robots `utils/alchemyLab`, with no page, store or renderer in it. Browser, server and Holodeck use the same files. Element ids and shelf places never change.
- **Saves:** one progress object that merges in any order without losing a globe, so two devices never have to choose. A fresh start raises its `era`, and the highest era wins.
- **Who made the room:** the last place on the last shelf answers it. The answer is in the catalog, under `owner`.
- **AR:** the laboratory in the player's own room is t-016, on the Hidden Worlds runtime. It comes after the VR room.
