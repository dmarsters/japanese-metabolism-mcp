# Metabolism Visual Vocabulary MCP Server

A categorical decomposition of the Japanese Metabolism architectural movement (1960–) into composable visual parameters for image generation prompt enhancement.

## Background

Metabolism (*Shinchintaisha*, 新陳代謝) was launched in 1960 by a group of young Japanese architects — Kenzo Tange, Kisho Kurokawa, Fumihiko Maki, Kiyonori Kikutake, and graphic designer Kiyoshi Awazu — who proposed that cities and buildings should be designed as living organisms capable of growth, transformation, and regeneration. Their work produced a remarkably systematic structural grammar: megastructures as spines, plug-in capsules as cells, connective infrastructure as vascular systems, and temporal layering that encoded component lifespan directly into form.

This MCP server extracts that grammar into an 8-dimensional taxonomy with categorical composition rules, making Metabolism's visual language available as deterministic building blocks for AI image generation pipelines.

## Architecture

Three-layer cost-optimization pattern:

```
Layer 1: Deterministic taxonomy (zero LLM cost)
         Enums, keyword matching, canonical lookups

Layer 2: Categorical composition via olog mappings
         Cross-dimensional coherence scores, functorial products

Layer 3: Creative synthesis prompt assembly (single LLM call target)
         Prompt skeleton + vocabulary fragments → final prompt
```

## Taxonomy Dimensions

The server decomposes Metabolism's visual language across 8 orthogonal axes:

| Dimension | Range | Description |
|-----------|-------|-------------|
| **Structural Grammar** | megastructure → service_core | Primary structural role in the metabolic organism |
| **Temporal Layer** | eternal → ephemeral | Replacement cycle / permanence gradient (anticipating Brand's shearing layers) |
| **Morphological Mode** | biomorphic → tensile_membrane | Position on the organic-geometric continuum |
| **Scale Register** | capsule_interior → aerial | Operative scale of the composition |
| **Growth Pattern** | linear_spine → floating_array | How the structure extends or reproduces |
| **Density/Porosity** | monolithic → void_dominant | Solid-to-void ratio of the structural lattice |
| **Metabolic Phase** | germinal → ruined | Current state in the life cycle |
| **Material Expression** | raw_concrete → mixed_industrial | Dominant material vocabulary |

## Olog Cross-Mappings

Three pre-computed categorical composition layers map dimension pairings to coherence scores and prompt vocabulary:

- **Structural × Temporal** — e.g. `(capsule, eternal)` → coherence 0.2, vocabulary: *"fossilized capsule, capsule as monument to impermanence"*
- **Morphology × Growth** — e.g. `(biomorphic, cellular_division)` → coherence 1.0, vocabulary: *"coral-like accretion, cellular budding, organic colony growth"*
- **Scale × Density** — e.g. `(aerial, suspended)` → coherence 1.0, vocabulary: *"suspended aerial city, hanging dwelling clusters, sky-city canopy"*

Low coherence scores indicate structural tension between dimensions — not failure, but novel compositional territory that extends the Metabolism vocabulary beyond canonical forms.

## Canonical Reference Works

Seven fully decomposed reference works serve as anchors in the parameter space:

| Key | Architect | Year | Type |
|-----|-----------|------|------|
| `nakagin_capsule_tower` | Kisho Kurokawa | 1972 | Built (demolished 2022) |
| `helix_city` | Kisho Kurokawa | 1961 | Unbuilt proposal |
| `marine_city` | Kiyonori Kikutake | 1963 | Unbuilt proposal |
| `sky_house` | Kiyonori Kikutake | 1958 | Built |
| `tokyo_bay_plan` | Kenzo Tange | 1960 | Unbuilt proposal |
| `expo_70_festival_plaza` | Kenzo Tange | 1970 | Built (temporary) |
| `clusters_in_the_air` | Arata Isozaki | 1962 | Unbuilt proposal |

Each work carries full parameter decomposition, visual signature description, and compositional parameters with geometric specifics (capsule rhythm, void-between-helices, undersurface habitation patterns, etc.).

## Tools

### `metabolism_list_taxonomy`
Returns all 8 dimensions with their enum values. No parameters. Use this to explore the parameter space.

### `metabolism_decompose_intent`
Deterministic keyword extraction from natural language → Metabolism taxonomy coordinates with confidence scores and keyword evidence.

**Input:** `prompt` (natural language description)
**Output:** Per-dimension value/confidence/evidence, unmapped dimensions, suggested defaults

### `metabolism_map_parameters`
Maps explicit parameter selections across all 8 dimensions to visual vocabulary fragments, olog coherence scores, and an assembled prompt skeleton.

**Input:** All 8 taxonomy dimensions as enum values
**Output:** Olog mappings with coherence, prompt fragments, compositional notes, prompt skeleton

### `metabolism_get_reference`
Retrieves full categorical decomposition of canonical works. Pass no key to list all available works.

**Input:** `work_key` (optional)
**Output:** Complete work parameters, visual signature, compositional parameters

### `metabolism_compose`
Functorial product of two parameter sets. Identifies harmonic alignments, tension dimensions, and generates emergent vocabulary at intersection points.

**Input:** Two complete 6-dimension parameter sets (A and B)
**Output:** Dimension-by-dimension analysis, tension ratio, emergent vocabulary, compositional character

### `metabolism_enhance_prompt`
Full pipeline: intent → keyword decomposition → parameter mapping → olog lookup → prompt assembly. Primary entry point for prompt enhancement.

**Input:** `prompt` (natural language)
**Output:** Decomposition summary, resolved parameters, coherence, prompt fragments, enhanced prompt

## Deployment

### FastMCP Cloud

Entry point: `metabolism_mcp.py:mcp`

The server exports a `create_server()` function that returns the FastMCP server object. Cloud handles the event loop.

### Local

```bash
pip install fastmcp pydantic
python metabolism_mcp.py
```

### Project Structure

```
metabolism-visual-vocabulary-mcp/
├── metabolism_mcp.py    # Server implementation
├── pyproject.toml       # Package configuration
└── README.md
```

## Usage Examples

### Decompose a natural language prompt

```
metabolism_decompose_intent("A massive organic coral-like tower rising 
from the ocean with floating capsule modules")
```

Maps to: structural_grammar=megastructure, morphological_mode=biomorphic, scale_register=oceanic, growth_pattern=floating_array, with confidence scores and keyword evidence.

### Compose two reference works

Use `metabolism_get_reference` to pull parameters from Nakagin Capsule Tower and Marine City, then `metabolism_compose` to find their intersection — where modular plug-in meets oceanic biomorphism.

### Full enhancement pipeline

```
metabolism_enhance_prompt("A brutalist concrete platform hovering above 
an old city with suspended dwelling pods hanging below")
```

Returns resolved parameters, coherence 0.65, and a prompt skeleton rich with vocabulary fragments like *"raised concrete deck | hovering ground plane | projecting concrete mass | pendant modules"*.

## Extending the Server

The server is designed for expansion:

- **New canonical works** — Add entries to `CANONICAL_WORKS` dict with full parameter decomposition
- **New olog pairings** — Extend `STRUCTURAL_TEMPORAL_OLOG`, `MORPHOLOGY_GROWTH_OLOG`, or `SCALE_DENSITY_OLOG`
- **New dimensions** — Add enum classes and integrate into existing tools
- **Cross-domain composition** — The metabolism taxonomy can be functorially composed with other domain MCP servers (jazz, wine, heraldry, etc.) via the standard olog architecture

## License

MIT
