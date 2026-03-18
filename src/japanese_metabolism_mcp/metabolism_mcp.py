"""
Japanese Metabolism Visual Vocabulary MCP Server

Categorical decomposition of the Metabolism architectural movement (1960-) 
into composable visual parameters for image generation prompt enhancement.

Three-layer architecture:
  Layer 1: Deterministic taxonomy (zero LLM cost)
  Layer 2: Categorical composition via olog mappings
  Layer 3: Creative synthesis prompt assembly (single LLM call target)

Reference canon:
  Kurokawa - Nakagin Capsule Tower, Helix City, Agricultural City
  Kikutake - Sky House, Marine City, Ocean City
  Tange - Tokyo Bay Plan, Expo '70 Festival Plaza
  Maki - Investigations in Collective Form
  Isozaki - City in the Air, Clusters in the Air
"""

from fastmcp import FastMCP
from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional, List, Dict, Any
from enum import Enum
import json
import numpy as np

mcp = FastMCP("metabolism_mcp")

# ============================================================
# LAYER 1: DETERMINISTIC TAXONOMIES
# ============================================================

class StructuralGrammar(str, Enum):
    """Primary structural role in the metabolic organism."""
    MEGASTRUCTURE = "megastructure"       # Spine/trunk/skeleton - the permanent frame
    CAPSULE = "capsule"                   # Cell/module - replaceable living unit
    CONNECTOR = "connector"               # Circulation/vascular - bridges, corridors, ducts
    PLATFORM = "platform"                 # Elevated ground plane - artificial terrain
    SPACE_FRAME = "space_frame"           # Three-dimensional lattice canopy
    SERVICE_CORE = "service_core"         # Vertical shaft containing utilities/circulation


class TemporalLayer(str, Enum):
    """Replacement cycle / permanence gradient (after Brand's shearing layers)."""
    ETERNAL = "eternal"                   # Geological timescale - foundations, megastructure cores
    STRUCTURAL = "structural"             # 50-100yr - primary load-bearing frames
    INFRASTRUCTURE = "infrastructure"     # 15-30yr - mechanical systems, service cores
    MODULE = "module"                     # 5-15yr - capsule units, plug-in rooms
    SURFACE = "surface"                   # 1-5yr - cladding, interior finishes
    EPHEMERAL = "ephemeral"               # Days-months - banners, projections, temporary attachments


class MorphologicalMode(str, Enum):
    """Position on the organic-geometric continuum."""
    BIOMORPHIC = "biomorphic"             # Coral growth, cellular division, branching
    HYBRID_ORGANIC = "hybrid_organic"     # Organic envelope with industrial skeleton
    CRYSTALLINE = "crystalline"           # Geometric but with natural growth logic
    MODULAR_GRID = "modular_grid"         # Pure repetition of standardized units
    BRUTALIST_MASS = "brutalist_mass"     # Monolithic concrete volumes
    TENSILE_MEMBRANE = "tensile_membrane" # Stretched surfaces, cable structures


class ScaleRegister(str, Enum):
    """Operative scale of the composition."""
    CAPSULE_INTERIOR = "capsule_interior"   # 2-10m² - the inhabitable cell
    BUILDING = "building"                    # Single structure with metabolic logic
    URBAN_CLUSTER = "urban_cluster"          # Group form - connected megastructures  
    MEGASTRUCTURE_CITY = "megastructure_city" # Tokyo Bay Plan scale - territorial
    OCEANIC = "oceanic"                      # Marine/floating city proposals
    AERIAL = "aerial"                        # Elevated/suspended city-in-the-air


class GrowthPattern(str, Enum):
    """How the structure extends or reproduces."""
    LINEAR_SPINE = "linear_spine"         # Extension along a single axis
    HELICAL = "helical"                   # Spiral growth upward (Helix City)
    RADIAL_BRANCH = "radial_branch"       # Branching from central core
    CELLULAR_DIVISION = "cellular_division" # Budding/splitting of modules
    VERTICAL_STACK = "vertical_stack"     # Aggregation by stacking
    CANTILEVERED = "cantilevered"         # Projecting outward from support
    PLUG_IN = "plug_in"                   # Discrete units attached to host structure
    FLOATING_ARRAY = "floating_array"     # Distributed on water surface


class DensityPorosity(str, Enum):
    """Solid-to-void ratio of the structural lattice."""
    MONOLITHIC = "monolithic"             # Near-solid mass, minimal openings
    DENSE_LATTICE = "dense_lattice"       # Heavy framework with regular voids
    OPEN_FRAME = "open_frame"             # Skeleton visible, capsules read as objects in space
    POROUS = "porous"                     # More void than solid, light filtering through
    SUSPENDED = "suspended"               # Elements hanging in open space
    VOID_DOMINANT = "void_dominant"       # Structure as minimal interruption of sky/sea


class MetabolicPhase(str, Enum):
    """Current state in the life cycle."""
    GERMINAL = "germinal"                 # Initial seed structure, awaiting growth
    GROWING = "growing"                   # Active extension/addition of modules
    MATURE = "mature"                     # Fully populated, dynamic equilibrium
    TRANSFORMING = "transforming"         # Replacing/upgrading modules while frame persists
    SHEDDING = "shedding"                 # Removing obsolete parts, revealing structure
    RUINED = "ruined"                     # Frame persists after modules are gone


class MaterialExpression(str, Enum):
    """Dominant material vocabulary."""
    RAW_CONCRETE = "raw_concrete"         # Béton brut - board-formed, exposed aggregate
    STEEL_FRAME = "steel_frame"           # Painted/galvanized structural steel
    CORTEN = "corten"                     # Weathering steel - controlled oxidation patina
    GLASS_MEMBRANE = "glass_membrane"     # Continuous glazing as environmental boundary
    PREFAB_PANEL = "prefab_panel"         # Factory-produced cladding modules
    MIXED_INDUSTRIAL = "mixed_industrial" # Heterogeneous assemblage of industrial materials


# ============================================================
# CANONICAL REFERENCE WORKS (deterministic lookup)
# ============================================================

CANONICAL_WORKS = {
    "nakagin_capsule_tower": {
        "architect": "Kisho Kurokawa",
        "year": 1972,
        "location": "Ginza, Tokyo",
        "structural_grammar": "megastructure + capsule",
        "temporal_layers": ["structural (twin concrete cores)", "module (140 capsules, designed for replacement)"],
        "morphological_mode": "modular_grid",
        "scale_register": "building",
        "growth_pattern": "plug_in",
        "density_porosity": "open_frame",
        "metabolic_phase": "shedding (demolished 2022)",
        "material_expression": "raw_concrete + prefab_panel",
        "visual_signature": "Stacked washing-machine-like pods bolted to twin interlocking concrete towers. Round porthole windows. Factory aesthetic meets habitation. Each capsule 2.5m × 4m × 2.5m with built-in appliances.",
        "compositional_parameters": {
            "capsule_rhythm": "irregular stacking with rotational variation",
            "core_to_capsule_ratio": "slim cores supporting dense capsule cluster",
            "porthole_as_eye": "circular windows create anthropomorphic reading",
            "joint_visibility": "bolt connections deliberately exposed"
        }
    },
    "helix_city": {
        "architect": "Kisho Kurokawa",
        "year": 1961,
        "location": "Unbuilt proposal",
        "structural_grammar": "megastructure",
        "temporal_layers": ["eternal (helical spine)", "module (attached living units)"],
        "morphological_mode": "hybrid_organic",
        "scale_register": "megastructure_city",
        "growth_pattern": "helical",
        "density_porosity": "open_frame",
        "metabolic_phase": "growing",
        "material_expression": "steel_frame + prefab_panel",
        "visual_signature": "DNA-like double helix towers rising to enormous height, with capsule units branching off the spiral spine. City as vertical chromosome.",
        "compositional_parameters": {
            "helix_pitch": "steep spiral creating vertical city canyon",
            "branching_angle": "capsules project at consistent angles from spine",
            "void_between_helices": "central void creates internal sky",
            "biological_metaphor_intensity": "high - explicitly references DNA"
        }
    },
    "marine_city": {
        "architect": "Kiyonori Kikutake",
        "year": 1963,
        "location": "Unbuilt proposal",
        "structural_grammar": "megastructure + platform",
        "temporal_layers": ["eternal (ocean-anchored columns)", "infrastructure (ring platforms)", "module (attached dwellings)"],
        "morphological_mode": "biomorphic",
        "scale_register": "oceanic",
        "growth_pattern": "radial_branch + floating_array",
        "density_porosity": "porous",
        "metabolic_phase": "growing",
        "material_expression": "steel_frame + raw_concrete",
        "visual_signature": "Cylindrical towers rising from the ocean, concentric ring platforms radiating outward like lily pads or coral formations. Dwelling units cluster underneath platforms like barnacles.",
        "compositional_parameters": {
            "water_surface_interaction": "structure emerges from and floats upon ocean",
            "concentric_ring_spacing": "platforms at varying heights create terraced profile",
            "undersurface_habitation": "inverted city hanging beneath platforms",
            "organic_silhouette": "profile reads as mushroom or coral polyp"
        }
    },
    "sky_house": {
        "architect": "Kiyonori Kikutake",
        "year": 1958,
        "location": "Tokyo",
        "structural_grammar": "platform + service_core",
        "temporal_layers": ["structural (four walls as legs)", "infrastructure (suspended mechanical)", "module (children's rooms originally hung below)"],
        "morphological_mode": "brutalist_mass",
        "scale_register": "building",
        "growth_pattern": "cantilevered",
        "density_porosity": "suspended",
        "metabolic_phase": "transforming",
        "material_expression": "raw_concrete",
        "visual_signature": "Square concrete platform elevated on four massive concrete walls, hovering above ground. Children's rooms were originally suspended from the underside like seed pods, designed to be added or removed as family composition changed.",
        "compositional_parameters": {
            "ground_separation": "platform floats above earth, asserting independence",
            "mass_vs_void": "heavy concrete box atop four walls framing open ground",
            "pendant_modules": "rooms hanging below like fruit from branch",
            "domestic_metabolism": "house reconfigures for family life cycle"
        }
    },
    "tokyo_bay_plan": {
        "architect": "Kenzo Tange",
        "year": 1960,
        "location": "Tokyo Bay (unbuilt)",
        "structural_grammar": "megastructure + connector",
        "temporal_layers": ["eternal (civic axis spanning bay)", "structural (A-frame residential megastructures)", "module (dwelling units)"],
        "morphological_mode": "crystalline",
        "scale_register": "megastructure_city",
        "growth_pattern": "linear_spine + radial_branch",
        "density_porosity": "dense_lattice",
        "metabolic_phase": "growing",
        "material_expression": "raw_concrete + steel_frame",
        "visual_signature": "A monumental linear axis stretching across Tokyo Bay, with branching A-frame megastructures containing housing. Highway loops and transit arteries form the circulatory system. Civic buildings anchored along the central spine.",
        "compositional_parameters": {
            "axis_dominance": "single civic spine organizes entire bay",
            "a_frame_rhythm": "triangular residential megastructures repeat along branches",
            "infrastructure_as_architecture": "highways are the primary visual form",
            "water_crossing": "architecture bridges water, asserting human territorial claim"
        }
    },
    "expo_70_festival_plaza": {
        "architect": "Kenzo Tange",
        "year": 1970,
        "location": "Osaka",
        "structural_grammar": "space_frame + platform",
        "temporal_layers": ["structural (space frame roof)", "ephemeral (exhibition contents)"],
        "morphological_mode": "tensile_membrane",
        "scale_register": "urban_cluster",
        "growth_pattern": "cantilevered",
        "density_porosity": "porous",
        "metabolic_phase": "mature",
        "material_expression": "steel_frame + glass_membrane",
        "visual_signature": "Enormous space frame roof hovering over an open plaza, supported by only six columns. The roof as artificial sky, creating covered public ground. Isamu Noguchi's sunken sculpture garden below.",
        "compositional_parameters": {
            "roof_as_sky": "space frame reads as constructed atmosphere",
            "column_minimalism": "six supports for vast canopy emphasizes floating quality",
            "ground_plane_freedom": "open plaza beneath allows free movement and event",
            "technology_as_spectacle": "structure itself is the exhibition"
        }
    },
    "clusters_in_the_air": {
        "architect": "Arata Isozaki",
        "year": 1962,
        "location": "Unbuilt proposal for Shinjuku",
        "structural_grammar": "megastructure + capsule",
        "temporal_layers": ["eternal (massive branching columns)", "module (housing clusters at joints)"],
        "morphological_mode": "hybrid_organic",
        "scale_register": "aerial",
        "growth_pattern": "radial_branch + vertical_stack",
        "density_porosity": "suspended",
        "metabolic_phase": "growing",
        "material_expression": "raw_concrete + steel_frame",
        "visual_signature": "Tree-like concrete columns rising from Shinjuku, branching at the top to support clusters of housing units high above the existing city. Living above the old city without demolishing it.",
        "compositional_parameters": {
            "arboreal_metaphor": "columns as trunks, housing clusters as canopy",
            "ground_liberation": "existing city continues beneath elevated new city",
            "cluster_density": "housing aggregates at branching nodes",
            "dual_city_reading": "old city below, new city above, coexisting"
        }
    }
}


# ============================================================
# LAYER 2: CATEGORICAL COMPOSITION (olog mappings)
# ============================================================

# Functorial mappings between taxonomy dimensions
# These define which combinations produce coherent compositions
# and what visual tensions arise from cross-category pairings

STRUCTURAL_TEMPORAL_OLOG = {
    ("megastructure", "eternal"): {
        "coherence": 1.0,
        "visual_reading": "monumental permanence, geological authority",
        "prompt_vocabulary": ["massive concrete core", "monolithic tower shaft", "enduring structural spine"]
    },
    ("megastructure", "module"): {
        "coherence": 0.3,
        "visual_reading": "tension: permanent frame demands impermanent reading",
        "prompt_vocabulary": ["temporary megastructure", "scaffold as architecture", "provisional monument"]
    },
    ("capsule", "module"): {
        "coherence": 1.0,
        "visual_reading": "designed replaceability, cellular identity",
        "prompt_vocabulary": ["plug-in living pod", "replaceable dwelling cell", "standardized habitat unit"]
    },
    ("capsule", "eternal"): {
        "coherence": 0.2,
        "visual_reading": "tension: temporary form claiming permanence",
        "prompt_vocabulary": ["fossilized capsule", "preserved module", "capsule as monument to impermanence"]
    },
    ("platform", "structural"): {
        "coherence": 0.95,
        "visual_reading": "elevated artificial ground, stable terrain",
        "prompt_vocabulary": ["raised concrete deck", "hovering ground plane", "artificial plateau"]
    },
    ("space_frame", "ephemeral"): {
        "coherence": 0.8,
        "visual_reading": "engineered impermanence, technological tent",
        "prompt_vocabulary": ["temporary lattice canopy", "festival space frame", "event infrastructure"]
    },
    ("connector", "infrastructure"): {
        "coherence": 1.0,
        "visual_reading": "circulatory system, urban vascular network",
        "prompt_vocabulary": ["bridge-corridor", "transit artery", "enclosed skyway", "utility spine"]
    },
    ("service_core", "infrastructure"): {
        "coherence": 1.0,
        "visual_reading": "vertical organ, mechanical heart",
        "prompt_vocabulary": ["utility shaft", "elevator-and-pipe core", "mechanical tower"]
    },
}

MORPHOLOGY_GROWTH_OLOG = {
    ("biomorphic", "cellular_division"): {
        "coherence": 1.0,
        "visual_reading": "architecture as organism, budding growth",
        "prompt_vocabulary": ["coral-like accretion", "cellular budding", "organic colony growth"]
    },
    ("biomorphic", "helical"): {
        "coherence": 0.95,
        "visual_reading": "DNA/vine growth pattern, biological spiral",
        "prompt_vocabulary": ["double helix tower", "vine-like spiral ascent", "chromosomal architecture"]
    },
    ("modular_grid", "plug_in"): {
        "coherence": 1.0,
        "visual_reading": "industrial assembly, mechanical attachment",
        "prompt_vocabulary": ["bolted capsule array", "snap-fit module grid", "industrial plug-in matrix"]
    },
    ("modular_grid", "vertical_stack"): {
        "coherence": 0.95,
        "visual_reading": "accumulative stacking, container logic",
        "prompt_vocabulary": ["stacked module tower", "container aggregation", "vertical capsule array"]
    },
    ("crystalline", "linear_spine"): {
        "coherence": 0.9,
        "visual_reading": "geometric growth along axis, crystal axis",
        "prompt_vocabulary": ["axial crystal formation", "spine with geometric branches", "ordered linear growth"]
    },
    ("brutalist_mass", "cantilevered"): {
        "coherence": 0.85,
        "visual_reading": "heavy mass defying gravity, dramatic overhang",
        "prompt_vocabulary": ["projecting concrete mass", "cantilevered brutalist volume", "gravity-defying slab"]
    },
    ("tensile_membrane", "floating_array"): {
        "coherence": 0.8,
        "visual_reading": "lightweight distributed surface, tent archipelago",
        "prompt_vocabulary": ["tensile membrane flotilla", "stretched fabric islands", "cable-supported ocean platforms"]
    },
    ("hybrid_organic", "radial_branch"): {
        "coherence": 0.95,
        "visual_reading": "tree-form with industrial bones, arboreal megastructure",
        "prompt_vocabulary": ["branching concrete tree", "structural canopy", "arboreal column cluster"]
    },
}

SCALE_DENSITY_OLOG = {
    ("capsule_interior", "monolithic"): {
        "coherence": 0.9,
        "visual_reading": "cocoon, total enclosure, womb-space",
        "prompt_vocabulary": ["sealed capsule interior", "enclosed living cell", "hermetic dwelling pod"]
    },
    ("capsule_interior", "void_dominant"): {
        "coherence": 0.3,
        "visual_reading": "tension: intimate scale with excessive openness",
        "prompt_vocabulary": ["exposed capsule", "transparent dwelling cell", "glass living pod in sky"]
    },
    ("megastructure_city", "dense_lattice"): {
        "coherence": 1.0,
        "visual_reading": "total city machine, metabolic metropolis",
        "prompt_vocabulary": ["dense urban megastructure", "lattice city", "three-dimensional urban fabric"]
    },
    ("oceanic", "porous"): {
        "coherence": 0.95,
        "visual_reading": "floating open city, marine settlement",
        "prompt_vocabulary": ["porous ocean platform", "permeable marine city", "sea-breathing architecture"]
    },
    ("aerial", "suspended"): {
        "coherence": 1.0,
        "visual_reading": "city in the sky, hanging habitation",
        "prompt_vocabulary": ["suspended aerial city", "hanging dwelling clusters", "sky-city canopy"]
    },
    ("building", "open_frame"): {
        "coherence": 0.95,
        "visual_reading": "skeleton visible, capsules as discrete objects",
        "prompt_vocabulary": ["exposed frame building", "capsule-studded tower", "readable structural skeleton"]
    },
}


# ============================================================
# LAYER 3: PROMPT SYNTHESIS TOOLS
# ============================================================

class MetabolismParametersInput(BaseModel):
    """Full parameter specification for a Metabolism-inspired composition."""
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    structural_grammar: StructuralGrammar = Field(
        ..., description="Primary structural role: megastructure, capsule, connector, platform, space_frame, service_core"
    )
    temporal_layer: TemporalLayer = Field(
        ..., description="Permanence gradient: eternal, structural, infrastructure, module, surface, ephemeral"
    )
    morphological_mode: MorphologicalMode = Field(
        ..., description="Organic-geometric continuum: biomorphic, hybrid_organic, crystalline, modular_grid, brutalist_mass, tensile_membrane"
    )
    scale_register: ScaleRegister = Field(
        ..., description="Operative scale: capsule_interior, building, urban_cluster, megastructure_city, oceanic, aerial"
    )
    growth_pattern: GrowthPattern = Field(
        ..., description="Extension mode: linear_spine, helical, radial_branch, cellular_division, vertical_stack, cantilevered, plug_in, floating_array"
    )
    density_porosity: DensityPorosity = Field(
        ..., description="Solid-to-void ratio: monolithic, dense_lattice, open_frame, porous, suspended, void_dominant"
    )
    metabolic_phase: MetabolicPhase = Field(
        default=MetabolicPhase.MATURE,
        description="Life cycle state: germinal, growing, mature, transforming, shedding, ruined"
    )
    material_expression: MaterialExpression = Field(
        default=MaterialExpression.RAW_CONCRETE,
        description="Dominant material: raw_concrete, steel_frame, corten, glass_membrane, prefab_panel, mixed_industrial"
    )


class IntentDecomposeInput(BaseModel):
    """Natural language input for decomposition into Metabolism parameters."""
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    prompt: str = Field(
        ..., description="Natural language description of desired architectural/visual composition",
        min_length=3, max_length=2000
    )


class ReferenceWorkInput(BaseModel):
    """Lookup a canonical Metabolism work."""
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    work_key: Optional[str] = Field(
        default=None,
        description="Key of specific work to retrieve. Use list_canonical_works to see available keys."
    )


class ComposeTwoInput(BaseModel):
    """Compose two Metabolism parameter sets via functorial mapping."""
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    structural_grammar_a: StructuralGrammar = Field(..., description="First composition: structural grammar")
    temporal_layer_a: TemporalLayer = Field(..., description="First composition: temporal layer")
    morphological_mode_a: MorphologicalMode = Field(..., description="First composition: morphological mode")
    growth_pattern_a: GrowthPattern = Field(..., description="First composition: growth pattern")
    scale_register_a: ScaleRegister = Field(..., description="First composition: scale register")
    density_porosity_a: DensityPorosity = Field(..., description="First composition: density/porosity")

    structural_grammar_b: StructuralGrammar = Field(..., description="Second composition: structural grammar")
    temporal_layer_b: TemporalLayer = Field(..., description="Second composition: temporal layer")
    morphological_mode_b: MorphologicalMode = Field(..., description="Second composition: morphological mode")
    growth_pattern_b: GrowthPattern = Field(..., description="Second composition: growth pattern")
    scale_register_b: ScaleRegister = Field(..., description="Second composition: scale register")
    density_porosity_b: DensityPorosity = Field(..., description="Second composition: density/porosity")


# ============================================================
# TOOL IMPLEMENTATIONS
# ============================================================

@mcp.tool(
    name="metabolism_map_parameters",
    annotations={
        "title": "Map Metabolism Visual Parameters",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_map_parameters(params: MetabolismParametersInput) -> str:
    """Map explicit Metabolism parameters to visual vocabulary and prompt fragments.

    Takes a full parameter specification across all 8 taxonomy dimensions and returns:
    - Olog coherence scores for key dimension pairings
    - Prompt vocabulary fragments for each dimension
    - Cross-dimensional compositional notes
    - Assembled prompt skeleton ready for creative synthesis

    Args:
        params (MetabolismParametersInput): Complete parameter specification

    Returns:
        str: JSON with mapped vocabulary, coherence scores, and prompt skeleton
    """
    result = {
        "parameters": {
            "structural_grammar": params.structural_grammar.value,
            "temporal_layer": params.temporal_layer.value,
            "morphological_mode": params.morphological_mode.value,
            "scale_register": params.scale_register.value,
            "growth_pattern": params.growth_pattern.value,
            "density_porosity": params.density_porosity.value,
            "metabolic_phase": params.metabolic_phase.value,
            "material_expression": params.material_expression.value,
        },
        "olog_mappings": {},
        "prompt_fragments": [],
        "compositional_notes": [],
    }

    # Check structural × temporal coherence
    st_key = (params.structural_grammar.value, params.temporal_layer.value)
    if st_key in STRUCTURAL_TEMPORAL_OLOG:
        mapping = STRUCTURAL_TEMPORAL_OLOG[st_key]
        result["olog_mappings"]["structural_temporal"] = mapping
        result["prompt_fragments"].extend(mapping["prompt_vocabulary"])
    else:
        result["olog_mappings"]["structural_temporal"] = {
            "coherence": 0.5,
            "visual_reading": f"unmapped pairing: {st_key[0]} × {st_key[1]} — novel territory",
            "prompt_vocabulary": [f"{st_key[0]} with {st_key[1]} temporality"]
        }

    # Check morphology × growth coherence
    mg_key = (params.morphological_mode.value, params.growth_pattern.value)
    if mg_key in MORPHOLOGY_GROWTH_OLOG:
        mapping = MORPHOLOGY_GROWTH_OLOG[mg_key]
        result["olog_mappings"]["morphology_growth"] = mapping
        result["prompt_fragments"].extend(mapping["prompt_vocabulary"])
    else:
        result["olog_mappings"]["morphology_growth"] = {
            "coherence": 0.5,
            "visual_reading": f"unmapped pairing: {mg_key[0]} × {mg_key[1]} — novel territory",
            "prompt_vocabulary": [f"{mg_key[0]} form with {mg_key[1]} growth"]
        }

    # Check scale × density coherence
    sd_key = (params.scale_register.value, params.density_porosity.value)
    if sd_key in SCALE_DENSITY_OLOG:
        mapping = SCALE_DENSITY_OLOG[sd_key]
        result["olog_mappings"]["scale_density"] = mapping
        result["prompt_fragments"].extend(mapping["prompt_vocabulary"])
    else:
        result["olog_mappings"]["scale_density"] = {
            "coherence": 0.5,
            "visual_reading": f"unmapped pairing: {sd_key[0]} × {sd_key[1]} — novel territory",
            "prompt_vocabulary": [f"{sd_key[0]} at {sd_key[1]} density"]
        }

    # Material vocabulary
    material_vocab = {
        "raw_concrete": ["board-formed concrete", "exposed aggregate surface", "béton brut texture", "formwork imprint pattern"],
        "steel_frame": ["painted structural steel", "bolted flange connections", "I-beam grid", "welded joint details"],
        "corten": ["weathering steel patina", "controlled rust surface", "oxidized orange-brown", "self-protecting corrosion"],
        "glass_membrane": ["continuous curtain wall", "reflective glass envelope", "transparent boundary", "glazed membrane"],
        "prefab_panel": ["factory-finished cladding", "modular panel rhythm", "standardized surface modules", "snap-fit facade"],
        "mixed_industrial": ["heterogeneous material collage", "exposed utility lines", "raw industrial assemblage"],
    }
    if params.material_expression.value in material_vocab:
        result["prompt_fragments"].extend(material_vocab[params.material_expression.value])

    # Metabolic phase vocabulary
    phase_vocab = {
        "germinal": ["initial structural seed", "foundation awaiting growth", "first vertical gesture"],
        "growing": ["active construction edge", "cranes and scaffolding", "modules being attached", "expansion in progress"],
        "mature": ["fully populated structure", "all modules occupied", "dynamic equilibrium of parts"],
        "transforming": ["modules being swapped", "old capsules removed while new ones attach", "renovation as metabolism"],
        "shedding": ["exposed skeleton after module removal", "bare structural frame", "architectural fossil"],
        "ruined": ["megastructure persisting after capsule decay", "concrete skeleton against sky", "monument to impermanence"],
    }
    if params.metabolic_phase.value in phase_vocab:
        result["prompt_fragments"].extend(phase_vocab[params.metabolic_phase.value])

    # Compute aggregate coherence
    coherences = [
        m.get("coherence", 0.5) if isinstance(m, dict) else 0.5
        for m in result["olog_mappings"].values()
    ]
    result["aggregate_coherence"] = round(sum(coherences) / len(coherences), 3) if coherences else 0.5

    # Compositional notes based on tension/harmony
    if result["aggregate_coherence"] > 0.85:
        result["compositional_notes"].append(
            "High coherence: parameters align with canonical Metabolism compositions. "
            "Visual result will read as a clear reference to the movement."
        )
    elif result["aggregate_coherence"] > 0.6:
        result["compositional_notes"].append(
            "Moderate coherence: some parameter pairings create productive tension. "
            "Composition extends Metabolism vocabulary into adjacent territory."
        )
    else:
        result["compositional_notes"].append(
            "Low coherence: strong cross-dimensional tension present. "
            "Composition challenges Metabolism conventions — may produce novel visual territory."
        )

    # Assemble prompt skeleton
    result["prompt_skeleton"] = " | ".join(result["prompt_fragments"][:8])

    return json.dumps(result, indent=2)


@mcp.tool(
    name="metabolism_decompose_intent",
    annotations={
        "title": "Decompose Intent to Metabolism Parameters",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_decompose_intent(params: IntentDecomposeInput) -> str:
    """Decompose natural language into Metabolism visual vocabulary coordinates via keyword matching.

    Performs deterministic keyword extraction to map a prose description onto
    the 8-dimensional Metabolism taxonomy. Returns suggested parameter values
    with confidence scores and the keyword evidence for each mapping.

    Args:
        params (IntentDecomposeInput): Natural language prompt to decompose

    Returns:
        str: JSON with suggested parameters, confidence scores, and keyword evidence
    """
    prompt_lower = params.prompt.lower()

    # Keyword → taxonomy mappings
    structural_keywords = {
        "megastructure": ["megastructure", "mega", "spine", "trunk", "skeleton", "core tower", "main structure"],
        "capsule": ["capsule", "pod", "cell", "module", "unit", "cabin", "dwelling unit"],
        "connector": ["bridge", "corridor", "walkway", "skyway", "passage", "artery", "duct", "tube"],
        "platform": ["platform", "deck", "elevated ground", "raised", "hovering floor", "artificial ground"],
        "space_frame": ["space frame", "lattice roof", "canopy", "truss", "geodesic", "grid shell"],
        "service_core": ["service core", "utility shaft", "elevator core", "mechanical", "pipe shaft"],
    }

    temporal_keywords = {
        "eternal": ["eternal", "permanent", "geological", "monumental", "enduring", "timeless"],
        "structural": ["structural", "load-bearing", "framework", "long-term"],
        "infrastructure": ["infrastructure", "mechanical", "systems", "utilities", "pipes"],
        "module": ["replaceable", "swappable", "modular", "plug-in", "temporary unit"],
        "surface": ["cladding", "skin", "facade", "finish", "veneer"],
        "ephemeral": ["ephemeral", "temporary", "festival", "event", "installation", "pop-up"],
    }

    morphology_keywords = {
        "biomorphic": ["organic", "biological", "coral", "cellular", "living", "organism", "natural growth"],
        "hybrid_organic": ["hybrid", "tree-like", "arboreal", "branching", "organic skeleton"],
        "crystalline": ["crystal", "geometric growth", "faceted", "prismatic", "angular growth"],
        "modular_grid": ["grid", "modular", "repetitive", "standardized", "uniform", "matrix"],
        "brutalist_mass": ["brutalist", "massive", "heavy", "monolithic concrete", "solid", "chunky"],
        "tensile_membrane": ["tensile", "membrane", "tent", "cable", "stretched", "fabric", "lightweight"],
    }

    scale_keywords = {
        "capsule_interior": ["interior", "inside", "room", "cabin", "cockpit", "den"],
        "building": ["building", "tower", "house", "structure"],
        "urban_cluster": ["cluster", "complex", "campus", "district", "group form"],
        "megastructure_city": ["city", "metropolis", "urban", "bay plan", "territorial"],
        "oceanic": ["ocean", "marine", "floating", "sea", "aquatic", "water"],
        "aerial": ["aerial", "sky", "air", "elevated city", "above", "suspended city"],
    }

    growth_keywords = {
        "linear_spine": ["linear", "axis", "spine", "along", "extending"],
        "helical": ["helix", "spiral", "DNA", "coil", "twisting", "winding"],
        "radial_branch": ["radial", "branching", "radiating", "fan", "tree"],
        "cellular_division": ["cellular", "dividing", "budding", "splitting", "mitosis"],
        "vertical_stack": ["stacked", "stacking", "piled", "accumulated", "layered"],
        "cantilevered": ["cantilever", "projecting", "overhanging", "jutting", "extending out"],
        "plug_in": ["plug-in", "attached", "bolted", "clipped", "docked"],
        "floating_array": ["floating", "distributed", "archipelago", "scattered", "array on water"],
    }

    density_keywords = {
        "monolithic": ["monolithic", "solid", "massive", "impenetrable", "block"],
        "dense_lattice": ["dense", "heavy framework", "packed", "thick lattice"],
        "open_frame": ["open frame", "skeleton", "exposed structure", "frame visible"],
        "porous": ["porous", "permeable", "light filtering", "breathing", "perforated"],
        "suspended": ["suspended", "hanging", "dangling", "pendant"],
        "void_dominant": ["void", "open", "minimal structure", "sky dominant", "transparent"],
    }

    def match_dimension(keywords_map):
        scores = {}
        evidence = {}
        for value, keywords in keywords_map.items():
            matched = [kw for kw in keywords if kw in prompt_lower]
            if matched:
                scores[value] = len(matched) / len(keywords)
                evidence[value] = matched
        if scores:
            best = max(scores, key=scores.get)
            return {"value": best, "confidence": round(min(scores[best], 1.0), 2), "evidence": evidence.get(best, [])}
        return {"value": None, "confidence": 0.0, "evidence": []}

    result = {
        "input_prompt": params.prompt,
        "decomposition": {
            "structural_grammar": match_dimension(structural_keywords),
            "temporal_layer": match_dimension(temporal_keywords),
            "morphological_mode": match_dimension(morphology_keywords),
            "scale_register": match_dimension(scale_keywords),
            "growth_pattern": match_dimension(growth_keywords),
            "density_porosity": match_dimension(density_keywords),
        },
        "unmapped_dimensions": [],
        "suggested_defaults": {},
    }

    # Flag unmapped dimensions and suggest defaults
    defaults = {
        "structural_grammar": "megastructure",
        "temporal_layer": "structural",
        "morphological_mode": "modular_grid",
        "scale_register": "building",
        "growth_pattern": "plug_in",
        "density_porosity": "open_frame",
    }
    for dim, mapping in result["decomposition"].items():
        if mapping["value"] is None:
            result["unmapped_dimensions"].append(dim)
            result["suggested_defaults"][dim] = defaults.get(dim, "unknown")

    return json.dumps(result, indent=2)


@mcp.tool(
    name="metabolism_get_reference",
    annotations={
        "title": "Get Canonical Metabolism Reference Work",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_get_reference(params: ReferenceWorkInput) -> str:
    """Retrieve detailed visual vocabulary parameters for canonical Metabolism works.

    Returns the full categorical decomposition of a specific reference work,
    or lists all available works if no key is specified.

    Args:
        params (ReferenceWorkInput): Optional work_key to retrieve specific work

    Returns:
        str: JSON with complete work parameters and visual signature
    """
    if params.work_key is None:
        # List available works
        summary = {}
        for key, work in CANONICAL_WORKS.items():
            summary[key] = {
                "architect": work["architect"],
                "year": work["year"],
                "structural_grammar": work["structural_grammar"],
                "scale_register": work["scale_register"],
            }
        return json.dumps({"available_works": summary}, indent=2)

    work_key = params.work_key.lower().replace(" ", "_").replace("-", "_")
    if work_key not in CANONICAL_WORKS:
        available = list(CANONICAL_WORKS.keys())
        return json.dumps({
            "error": f"Work '{params.work_key}' not found",
            "available_keys": available
        }, indent=2)

    return json.dumps({"work": CANONICAL_WORKS[work_key]}, indent=2)


@mcp.tool(
    name="metabolism_compose",
    annotations={
        "title": "Compose Two Metabolism Parameter Sets",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_compose(params: ComposeTwoInput) -> str:
    """Functorially compose two Metabolism parameter specifications.

    Takes two complete parameter sets and produces a composed result that
    identifies structural tensions, harmonic alignments, and emergent
    visual vocabulary at the intersection.

    This is the categorical product in the Metabolism visual vocabulary:
    the composition maps (A × B) → C where C inherits coherent pairings
    from both inputs and generates novel vocabulary at tension points.

    Args:
        params (ComposeTwoInput): Two complete parameter specifications

    Returns:
        str: JSON with composed parameters, tension analysis, and emergent vocabulary
    """
    a = {
        "structural_grammar": params.structural_grammar_a.value,
        "temporal_layer": params.temporal_layer_a.value,
        "morphological_mode": params.morphological_mode_a.value,
        "growth_pattern": params.growth_pattern_a.value,
        "scale_register": params.scale_register_a.value,
        "density_porosity": params.density_porosity_a.value,
    }
    b = {
        "structural_grammar": params.structural_grammar_b.value,
        "temporal_layer": params.temporal_layer_b.value,
        "morphological_mode": params.morphological_mode_b.value,
        "growth_pattern": params.growth_pattern_b.value,
        "scale_register": params.scale_register_b.value,
        "density_porosity": params.density_porosity_b.value,
    }

    result = {
        "input_a": a,
        "input_b": b,
        "dimension_analysis": {},
        "harmonic_dimensions": [],
        "tension_dimensions": [],
        "emergent_vocabulary": [],
    }

    for dim in a:
        val_a = a[dim]
        val_b = b[dim]
        if val_a == val_b:
            result["dimension_analysis"][dim] = {
                "status": "harmonic",
                "shared_value": val_a,
                "note": f"Both compositions share {val_a} — reinforced visual identity"
            }
            result["harmonic_dimensions"].append(dim)
        else:
            result["dimension_analysis"][dim] = {
                "status": "tension",
                "value_a": val_a,
                "value_b": val_b,
                "note": f"Tension between {val_a} and {val_b} — generates compositional energy"
            }
            result["tension_dimensions"].append(dim)
            # Generate emergent vocabulary at tension points
            result["emergent_vocabulary"].append(
                f"{val_a}-to-{val_b} gradient across {dim.replace('_', ' ')}"
            )

    result["tension_ratio"] = round(
        len(result["tension_dimensions"]) / len(a), 2
    )

    if result["tension_ratio"] > 0.7:
        result["compositional_character"] = (
            "High tension composition: strong visual energy from cross-dimensional conflict. "
            "The composed form challenges both source vocabularies."
        )
    elif result["tension_ratio"] > 0.3:
        result["compositional_character"] = (
            "Balanced composition: harmonic foundations with productive tensions. "
            "The composed form extends both sources into shared territory."
        )
    else:
        result["compositional_character"] = (
            "Harmonic composition: strong alignment between sources. "
            "The composed form deepens a shared visual vocabulary."
        )

    return json.dumps(result, indent=2)


@mcp.tool(
    name="metabolism_list_taxonomy",
    annotations={
        "title": "List Metabolism Taxonomy Values",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_list_taxonomy() -> str:
    """List all taxonomy dimensions and their possible values.

    Returns the complete 8-dimensional Metabolism visual vocabulary taxonomy
    with descriptions for each value. Useful for understanding the parameter
    space before composing.

    Returns:
        str: JSON with all dimensions and their enum values with descriptions
    """
    def enum_to_list(enum_cls):
        return [{"value": e.value, "name": e.name} for e in enum_cls]

    taxonomy = {
        "structural_grammar": {
            "description": "Primary structural role in the metabolic organism",
            "values": enum_to_list(StructuralGrammar)
        },
        "temporal_layer": {
            "description": "Replacement cycle / permanence gradient",
            "values": enum_to_list(TemporalLayer)
        },
        "morphological_mode": {
            "description": "Position on the organic-geometric continuum",
            "values": enum_to_list(MorphologicalMode)
        },
        "scale_register": {
            "description": "Operative scale of the composition",
            "values": enum_to_list(ScaleRegister)
        },
        "growth_pattern": {
            "description": "How the structure extends or reproduces",
            "values": enum_to_list(GrowthPattern)
        },
        "density_porosity": {
            "description": "Solid-to-void ratio of the structural lattice",
            "values": enum_to_list(DensityPorosity)
        },
        "metabolic_phase": {
            "description": "Current state in the life cycle",
            "values": enum_to_list(MetabolicPhase)
        },
        "material_expression": {
            "description": "Dominant material vocabulary",
            "values": enum_to_list(MaterialExpression)
        },
    }
    return json.dumps(taxonomy, indent=2)


@mcp.tool(
    name="metabolism_enhance_prompt",
    annotations={
        "title": "Full Pipeline: Intent → Parameters → Prompt Enhancement",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False
    }
)
async def metabolism_enhance_prompt(params: IntentDecomposeInput) -> str:
    """Full enhancement pipeline: decompose intent, map parameters, assemble prompt.

    This is the primary entry point for prompt enhancement. Takes natural language,
    decomposes it into Metabolism taxonomy coordinates, maps those to visual
    vocabulary, and returns an assembled prompt skeleton with geometric specifications.

    Pipeline: intent → keyword decomposition → parameter mapping → olog lookup → prompt assembly

    Args:
        params (IntentDecomposeInput): Natural language prompt to enhance

    Returns:
        str: JSON with full pipeline results including enhanced prompt
    """
    # Step 1: Decompose
    decompose_input = IntentDecomposeInput(prompt=params.prompt)
    decompose_raw = await metabolism_decompose_intent(decompose_input)
    decomposition = json.loads(decompose_raw)

    # Step 2: Build parameter set from decomposition (use defaults for unmapped)
    defaults = {
        "structural_grammar": "megastructure",
        "temporal_layer": "structural",
        "morphological_mode": "modular_grid",
        "scale_register": "building",
        "growth_pattern": "plug_in",
        "density_porosity": "open_frame",
        "metabolic_phase": "mature",
        "material_expression": "raw_concrete",
    }

    resolved = {}
    for dim, mapping in decomposition["decomposition"].items():
        resolved[dim] = mapping["value"] if mapping["value"] else defaults[dim]

    # Add defaults for dimensions not in decomposition
    for dim in defaults:
        if dim not in resolved:
            resolved[dim] = defaults[dim]

    # Step 3: Map parameters
    map_input = MetabolismParametersInput(**{
        k: v for k, v in resolved.items()
    })
    map_raw = await metabolism_map_parameters(map_input)
    mapping_result = json.loads(map_raw)

    # Step 4: Assemble enhanced prompt
    original = params.prompt
    fragments = mapping_result.get("prompt_fragments", [])
    skeleton = mapping_result.get("prompt_skeleton", "")

    enhanced = {
        "original_prompt": original,
        "decomposition_summary": {
            dim: {
                "value": decomposition["decomposition"][dim]["value"],
                "confidence": decomposition["decomposition"][dim]["confidence"],
            }
            for dim in decomposition["decomposition"]
        },
        "resolved_parameters": resolved,
        "aggregate_coherence": mapping_result.get("aggregate_coherence", 0.5),
        "prompt_fragments": fragments,
        "prompt_skeleton": skeleton,
        "compositional_notes": mapping_result.get("compositional_notes", []),
        "enhanced_prompt": f"{original}. Metabolism architectural vocabulary: {skeleton}",
    }

    return json.dumps(enhanced, indent=2)


# ============================================================
# PHASE 2.6: RHYTHMIC COMPOSITION — 5D NORMALIZED MORPHOSPACE
# ============================================================
#
# Maps the 8-dimensional categorical taxonomy to a continuous 5D
# parameter space suitable for forced orbit integration, rhythmic
# preset oscillation, and Tier 4D multi-domain composition.
#
# The 5 continuous axes compress the 8 categorical dimensions
# into their principal aesthetic gradients:
#
#   organic_geometric:   biomorphic coral ←→ modular grid
#   permanence:          ephemeral event  ←→ eternal monument
#   structural_density:  void dominant    ←→ monolithic mass
#   scale_magnitude:     capsule interior ←→ megastructure city
#   growth_vitality:     ruin / shedding  ←→ germinal / growing
#
# All values normalized to [0.0, 1.0].

METABOLISM_PARAMETER_NAMES = [
    "organic_geometric",
    "permanence",
    "structural_density",
    "scale_magnitude",
    "growth_vitality",
]

# Canonical states anchored to the reference works in the taxonomy.
# Each state represents a distinct region of Metabolism morphospace.
METABOLISM_COORDINATES = {
    "nakagin_capsule": {
        # Nakagin Capsule Tower — Kurokawa 1972
        # Modular plug-in building, open frame, shedding phase
        "organic_geometric": 0.85,
        "permanence": 0.40,
        "structural_density": 0.50,
        "scale_magnitude": 0.30,
        "growth_vitality": 0.25,
    },
    "marine_city": {
        # Marine City — Kikutake 1963
        # Biomorphic oceanic megastructure, porous, growing
        "organic_geometric": 0.10,
        "permanence": 0.65,
        "structural_density": 0.30,
        "scale_magnitude": 0.90,
        "growth_vitality": 0.85,
    },
    "tokyo_bay": {
        # Tokyo Bay Plan — Tange 1960
        # Crystalline linear megastructure city, dense, eternal axis
        "organic_geometric": 0.75,
        "permanence": 0.90,
        "structural_density": 0.80,
        "scale_magnitude": 1.00,
        "growth_vitality": 0.70,
    },
    "expo_festival": {
        # Expo '70 Festival Plaza — Tange 1970
        # Ephemeral tensile space frame, porous, mature equilibrium
        "organic_geometric": 0.55,
        "permanence": 0.10,
        "structural_density": 0.20,
        "scale_magnitude": 0.55,
        "growth_vitality": 0.50,
    },
    "helix_tower": {
        # Helix City — Kurokawa 1961
        # DNA-spiral hybrid organic megastructure, open frame, growing
        "organic_geometric": 0.30,
        "permanence": 0.70,
        "structural_density": 0.45,
        "scale_magnitude": 0.85,
        "growth_vitality": 0.90,
    },
    "sky_platform": {
        # Sky House — Kikutake 1958
        # Elevated brutalist platform, dense mass, transforming
        "organic_geometric": 0.80,
        "permanence": 0.75,
        "structural_density": 0.65,
        "scale_magnitude": 0.20,
        "growth_vitality": 0.55,
    },
    "aerial_cluster": {
        # Clusters in the Air — Isozaki 1962
        # Arboreal hybrid organic, suspended, growing
        "organic_geometric": 0.40,
        "permanence": 0.60,
        "structural_density": 0.35,
        "scale_magnitude": 0.80,
        "growth_vitality": 0.80,
    },
}


# Period strategy:
#   [14] fills gap 12-15 — novel LCM with 12 (84)
#   [18] syncs nuclear, catastrophe, diatom — 3-domain lock
#   [20] syncs microscopy, catastrophe, diatom — 3-domain lock
#   [22] syncs catastrophe, heraldic — 2-domain lock
#   [26] fills gap 25-30 — novel harmonics
#   [30] syncs microscopy, diatom, heraldic — 3-domain lock
METABOLISM_RHYTHMIC_PRESETS = {
    "capsule_replacement": {
        "description": "Module replacement rhythm: plug-in grid ↔ ephemeral event",
        "state_a": "nakagin_capsule",
        "state_b": "expo_festival",
        "pattern": "sinusoidal",
        "num_cycles": 4,
        "steps_per_cycle": 14,
        "period": 14,
        "use_case": "Rapid modular reconfiguration cycle between permanent frame and temporary event",
        "visual_effect": "Capsules snapping on/off structural spine at festival tempo",
    },
    "metabolic_cycle": {
        "description": "Life cycle oscillation: static module ↔ dynamic organism",
        "state_a": "nakagin_capsule",
        "state_b": "helix_tower",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 18,
        "period": 18,
        "use_case": "Transition between mechanical assembly and biological growth metaphor",
        "visual_effect": "Grid dissolving into spiral, bolts becoming branches",
    },
    "permanence_wave": {
        "description": "Temporal gradient sweep: ephemeral tent ↔ eternal monument",
        "state_a": "expo_festival",
        "state_b": "tokyo_bay",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 20,
        "period": 20,
        "use_case": "Exploring the full permanence gradient from pop-up to megalith",
        "visual_effect": "Tensile membrane slowly solidifying into monumental concrete axis",
    },
    "scale_oscillation": {
        "description": "Scale sweep: intimate platform ↔ territorial megastructure",
        "state_a": "sky_platform",
        "state_b": "tokyo_bay",
        "pattern": "triangular",
        "num_cycles": 2,
        "steps_per_cycle": 22,
        "period": 22,
        "use_case": "Zooming between domestic Metabolism and territorial megastructure city",
        "visual_effect": "Single elevated house expanding fractal-like into city-spanning lattice",
    },
    "growth_pulse": {
        "description": "Growth mode transition: oceanic biomorphic ↔ aerial suspended",
        "state_a": "marine_city",
        "state_b": "aerial_cluster",
        "pattern": "sinusoidal",
        "num_cycles": 2,
        "steps_per_cycle": 26,
        "period": 26,
        "use_case": "Alternating between sea-rooted coral growth and sky-suspended canopy",
        "visual_effect": "Ocean platforms lifting into aerial clusters, water surface becoming sky",
    },
    "density_rhythm": {
        "description": "Density oscillation: porous marine ↔ dense elevated mass",
        "state_a": "marine_city",
        "state_b": "sky_platform",
        "pattern": "triangular",
        "num_cycles": 2,
        "steps_per_cycle": 30,
        "period": 30,
        "use_case": "Grand processional between open oceanic and compressed domestic Metabolism",
        "visual_effect": "Sea-porous lattice compressing into hovering concrete platform",
    },
}


# ============================================================
# PHASE 2.7: ATTRACTOR VISUALIZATION — VISUAL VOCABULARY TYPES
# ============================================================
#
# Each visual type is a named region of the 5D morphospace with
# associated image-generation keywords. Nearest-neighbor matching
# (Euclidean distance, weight cutoff ~0.15) selects the vocabulary
# for any arbitrary parameter coordinate.

METABOLISM_VISUAL_TYPES = {
    "capsule_cluster": {
        "coordinates": {
            "organic_geometric": 0.85,
            "permanence": 0.40,
            "structural_density": 0.50,
            "scale_magnitude": 0.30,
            "growth_vitality": 0.25,
        },
        "keywords": [
            "modular plug-in capsule array bolted to twin concrete cores",
            "circular porthole windows in factory-produced dwelling pods",
            "exposed bolt connections between capsule and megastructure frame",
            "industrial repetition with rotational variation at each unit",
            "Nakagin-inspired metabolist architecture at building scale",
            "standardized habitat cells reading as discrete objects in open frame",
            "prefabricated panel cladding with mechanical joint details",
        ],
        "optical_properties": {
            "dominant_palette": ["concrete gray", "off-white panel", "chrome fastener"],
            "light_behavior": "hard shadows from capsule projections, porthole glow at night",
            "surface_quality": "smooth prefab panel against rough board-formed concrete",
        },
    },
    "megastructure_spine": {
        "coordinates": {
            "organic_geometric": 0.75,
            "permanence": 0.90,
            "structural_density": 0.80,
            "scale_magnitude": 1.00,
            "growth_vitality": 0.70,
        },
        "keywords": [
            "monumental concrete civic axis stretching across water to horizon",
            "A-frame residential megastructures branching from central spine",
            "highway loop arteries as primary architectural form and circulation",
            "dense three-dimensional lattice urban fabric at territorial scale",
            "crystalline geometric growth pattern extending along single axis",
            "infrastructure elevated to the status of monumental architecture",
            "brutalist megastructure city with geological permanence",
        ],
        "optical_properties": {
            "dominant_palette": ["raw concrete", "asphalt gray", "steel blue"],
            "light_behavior": "deep canyon shadows between A-frames, glinting highway curves",
            "surface_quality": "board-formed concrete texture at massive scale",
        },
    },
    "biomorphic_marine": {
        "coordinates": {
            "organic_geometric": 0.10,
            "permanence": 0.65,
            "structural_density": 0.30,
            "scale_magnitude": 0.90,
            "growth_vitality": 0.85,
        },
        "keywords": [
            "cylindrical towers rising from ocean surface like coral polyps",
            "concentric ring platforms radiating outward as floating lily pads",
            "dwelling units clustered beneath elevated platforms like barnacles",
            "porous permeable marine architecture breathing with the sea",
            "organic mushroom silhouette against open water horizon",
            "structural accretion following biological growth logic on water",
            "sea-surface interaction where architecture emerges from ocean",
        ],
        "optical_properties": {
            "dominant_palette": ["ocean blue-green", "concrete white", "rust patina"],
            "light_behavior": "water reflections rippling across undersurface habitation",
            "surface_quality": "salt-weathered concrete with marine encrustation",
        },
    },
    "helical_organism": {
        "coordinates": {
            "organic_geometric": 0.30,
            "permanence": 0.70,
            "structural_density": 0.45,
            "scale_magnitude": 0.85,
            "growth_vitality": 0.90,
        },
        "keywords": [
            "DNA-like double helix structural spine rising to enormous height",
            "capsule units branching off spiral at consistent projection angles",
            "vertical city canyon between twin intertwined helices",
            "biological chromosome metaphor realized at architectural scale",
            "hybrid organic form with visible industrial steel skeleton",
            "ascending spiral megastructure in active upward growth",
            "internal void sky framed by spiraling residential branches",
        ],
        "optical_properties": {
            "dominant_palette": ["steel frame silver", "glass blue", "prefab white"],
            "light_behavior": "helical shadow patterns rotating with sun position",
            "surface_quality": "industrial steel lattice with glazed capsule infill",
        },
    },
    "suspended_canopy": {
        "coordinates": {
            "organic_geometric": 0.45,
            "permanence": 0.40,
            "structural_density": 0.28,
            "scale_magnitude": 0.65,
            "growth_vitality": 0.65,
        },
        "keywords": [
            "tree-like concrete columns branching at summit to support canopy",
            "housing clusters hanging as pendant pods from elevated structure",
            "space frame roof hovering as constructed artificial sky above plaza",
            "ground plane liberated beneath suspended architectural canopy",
            "dual reading of existing city below and new city above",
            "tensile membrane stretched between minimal column supports",
            "arboreal megastructure with dwelling fruit at branching nodes",
        ],
        "optical_properties": {
            "dominant_palette": ["concrete trunk gray", "membrane white", "sky blue"],
            "light_behavior": "dappled light filtering through space frame lattice",
            "surface_quality": "massive trunk concrete below, light tensile above",
        },
    },
}


# ============================================================
# PHASE 2.6 / 2.7: DETERMINISTIC COMPUTATION HELPERS (Layer 2)
# ============================================================

def _metabolism_generate_oscillation(
    num_steps: int, num_cycles: float, pattern: str
) -> np.ndarray:
    """Generate oscillation alpha in [0, 1] for interpolation."""
    t = np.linspace(0, 2 * np.pi * num_cycles, num_steps, endpoint=False)
    if pattern == "sinusoidal":
        return 0.5 * (1.0 + np.sin(t))
    elif pattern == "triangular":
        t_norm = (t / (2 * np.pi)) % 1.0
        return np.where(t_norm < 0.5, 2.0 * t_norm, 2.0 * (1.0 - t_norm))
    elif pattern == "square":
        t_norm = (t / (2 * np.pi)) % 1.0
        return np.where(t_norm < 0.5, 0.0, 1.0)
    else:
        raise ValueError(f"Unknown oscillation pattern: {pattern}")


def _metabolism_nearest_visual_type(
    coords: Dict[str, float],
) -> tuple:
    """Find nearest visual type by Euclidean distance in 5D morphospace.

    Returns (type_id, distance, keywords, optical_properties).
    """
    point = np.array([coords.get(p, 0.5) for p in METABOLISM_PARAMETER_NAMES])
    best_id, best_dist = None, float("inf")
    for type_id, vtype in METABOLISM_VISUAL_TYPES.items():
        center = np.array(
            [vtype["coordinates"].get(p, 0.5) for p in METABOLISM_PARAMETER_NAMES]
        )
        dist = float(np.linalg.norm(point - center))
        if dist < best_dist:
            best_dist = dist
            best_id = type_id
    vtype = METABOLISM_VISUAL_TYPES[best_id]
    return best_id, best_dist, vtype["keywords"], vtype.get("optical_properties", {})


def _metabolism_cosine_interpolation(
    state_a: Dict[str, float],
    state_b: Dict[str, float],
    num_steps: int,
) -> List[Dict[str, float]]:
    """Smooth cosine interpolation between two canonical states."""
    vec_a = np.array([state_a[p] for p in METABOLISM_PARAMETER_NAMES])
    vec_b = np.array([state_b[p] for p in METABOLISM_PARAMETER_NAMES])
    trajectory = []
    for i in range(num_steps):
        t = i / max(num_steps - 1, 1)
        alpha = 0.5 * (1.0 - np.cos(np.pi * t))
        point = (1.0 - alpha) * vec_a + alpha * vec_b
        trajectory.append(
            {p: round(float(point[j]), 6) for j, p in enumerate(METABOLISM_PARAMETER_NAMES)}
        )
    return trajectory


# ============================================================
# PHASE 2.6 TOOLS
# ============================================================

@mcp.tool(
    name="get_metabolism_coordinates",
    annotations={
        "title": "Get Metabolism 5D Morphospace Coordinates",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def get_metabolism_coordinates(name: str) -> str:
    """Extract normalized 5D coordinates for a canonical Metabolism state.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Returns exact coordinates for canonical states (nakagin_capsule,
    marine_city, tokyo_bay, expo_festival, helix_tower, sky_platform,
    aerial_cluster). For unrecognized names, returns the nearest
    canonical state by keyword similarity.

    Coordinates are suitable for trajectory computation, rhythmic
    composition, attractor visualization, and Tier 4D multi-domain
    composition.

    Args:
        name: Canonical state name or descriptive keyword

    Returns:
        JSON with coordinates, parameter names, and match metadata
    """
    key = name.lower().replace(" ", "_").replace("-", "_")

    # Exact match
    if key in METABOLISM_COORDINATES:
        return json.dumps({
            "state_name": key,
            "coordinates": METABOLISM_COORDINATES[key],
            "parameter_names": METABOLISM_PARAMETER_NAMES,
            "match_type": "exact_canonical",
        }, indent=2)

    # Fuzzy: find nearest by keyword overlap
    best_key, best_score = None, -1
    for ckey in METABOLISM_COORDINATES:
        # Simple substring overlap scoring
        score = sum(1 for part in key.split("_") if part in ckey)
        if score > best_score:
            best_score = score
            best_key = ckey

    if best_key and best_score > 0:
        return json.dumps({
            "state_name": best_key,
            "query": name,
            "coordinates": METABOLISM_COORDINATES[best_key],
            "parameter_names": METABOLISM_PARAMETER_NAMES,
            "match_type": "nearest_keyword",
            "match_score": best_score,
        }, indent=2)

    return json.dumps({
        "error": f"No canonical state found for '{name}'",
        "available_states": list(METABOLISM_COORDINATES.keys()),
        "parameter_names": METABOLISM_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool(
    name="list_metabolism_rhythmic_presets",
    annotations={
        "title": "List Metabolism Phase 2.6 Rhythmic Presets",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def list_metabolism_rhythmic_presets() -> str:
    """List all Phase 2.6 rhythmic presets with parameters and period strategy.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Returns preset names, periods, oscillation patterns, state pairs,
    and descriptions. Periods [14, 18, 20, 22, 26, 30] are strategically
    chosen for multi-domain composition:
      14 — fills gap 12-15
      18 — syncs nuclear, catastrophe, diatom
      20 — syncs microscopy, catastrophe, diatom
      22 — syncs catastrophe, heraldic
      26 — fills gap 25-30
      30 — syncs microscopy, diatom, heraldic

    Returns:
        JSON with all presets, period spectrum, and attractor notes
    """
    presets_out = {}
    for name, cfg in METABOLISM_RHYTHMIC_PRESETS.items():
        presets_out[name] = {
            "description": cfg["description"],
            "states": f"{cfg['state_a']} ↔ {cfg['state_b']}",
            "pattern": cfg["pattern"],
            "cycles": cfg["num_cycles"],
            "steps_per_cycle": cfg["steps_per_cycle"],
            "period": cfg["period"],
            "total_steps": cfg["num_cycles"] * cfg["steps_per_cycle"],
            "use_case": cfg["use_case"],
            "visual_effect": cfg["visual_effect"],
        }

    periods = sorted(set(c["period"] for c in METABOLISM_RHYTHMIC_PRESETS.values()))

    return json.dumps({
        "presets": presets_out,
        "total_presets": len(presets_out),
        "period_spectrum": periods,
        "emergent_attractor_notes": {
            "strategy": f"Periods {periods} optimized for multi-domain composition",
            "expected_harmonics": [2 * p for p in periods],
            "expected_lcm": [42, 60, 90, 180, 210, 390],
            "expected_beats": [abs(a - b) for i, a in enumerate(periods) for b in periods[i + 1:]],
            "gap_filling_potential": [14, 26],
            "sync_periods": {
                "18": ["nuclear", "catastrophe", "diatom"],
                "20": ["microscopy", "catastrophe", "diatom"],
                "22": ["catastrophe", "heraldic"],
                "30": ["microscopy", "diatom", "heraldic"],
            },
        },
    }, indent=2)


@mcp.tool(
    name="apply_metabolism_rhythmic_preset",
    annotations={
        "title": "Apply Metabolism Rhythmic Preset",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def apply_metabolism_rhythmic_preset(preset_name: str) -> str:
    """Apply a Phase 2.6 rhythmic preset, generating a complete oscillation.

    Layer 2: Deterministic sequence generation (0 tokens).

    Returns a trajectory of 5D coordinate states tracing one complete
    cycle of the preset oscillation. Output is directly usable by:
    - Tier 4D integrate_forced_limit_cycle for single-domain orbits
    - Tier 4D integrate_forced_limit_cycle_multi_domain for composition
    - Phase 2.7 generate_metabolism_attractor_prompt for keyframe prompts

    Args:
        preset_name: One of capsule_replacement, metabolic_cycle,
                     permanence_wave, scale_oscillation, growth_pulse,
                     density_rhythm

    Returns:
        JSON with trajectory array, metadata, and preset configuration
    """
    key = preset_name.lower().replace(" ", "_").replace("-", "_")
    if key not in METABOLISM_RHYTHMIC_PRESETS:
        return json.dumps({
            "error": f"Unknown preset '{preset_name}'",
            "available_presets": list(METABOLISM_RHYTHMIC_PRESETS.keys()),
        }, indent=2)

    cfg = METABOLISM_RHYTHMIC_PRESETS[key]
    state_a = METABOLISM_COORDINATES[cfg["state_a"]]
    state_b = METABOLISM_COORDINATES[cfg["state_b"]]

    total_steps = cfg["num_cycles"] * cfg["steps_per_cycle"]
    alpha = _metabolism_generate_oscillation(
        total_steps, cfg["num_cycles"], cfg["pattern"]
    )

    vec_a = np.array([state_a[p] for p in METABOLISM_PARAMETER_NAMES])
    vec_b = np.array([state_b[p] for p in METABOLISM_PARAMETER_NAMES])
    raw_traj = np.outer(1.0 - alpha, vec_a) + np.outer(alpha, vec_b)

    trajectory = []
    for i in range(total_steps):
        step = {"step": i}
        for j, p in enumerate(METABOLISM_PARAMETER_NAMES):
            step[p] = round(float(raw_traj[i, j]), 6)
        trajectory.append(step)

    return json.dumps({
        "preset": key,
        "description": cfg["description"],
        "state_a": cfg["state_a"],
        "state_b": cfg["state_b"],
        "pattern": cfg["pattern"],
        "period": cfg["period"],
        "total_steps": total_steps,
        "num_cycles": cfg["num_cycles"],
        "parameter_names": METABOLISM_PARAMETER_NAMES,
        "trajectory": trajectory,
    }, indent=2)


@mcp.tool(
    name="compute_metabolism_trajectory",
    annotations={
        "title": "Compute Smooth Trajectory Between Metabolism States",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def compute_metabolism_trajectory(
    start_state: str,
    end_state: str,
    num_steps: int = 30,
) -> str:
    """Compute smooth cosine interpolation between two canonical states.

    Layer 2: Deterministic computation (0 tokens).

    Generates a trajectory through the 5D Metabolism morphospace using
    cosine interpolation for smooth acceleration/deceleration at endpoints.

    Args:
        start_state: Starting canonical state name
        end_state: Target canonical state name
        num_steps: Number of interpolation steps (default 30)

    Returns:
        JSON with trajectory, distance, and convergence analysis
    """
    s_key = start_state.lower().replace(" ", "_").replace("-", "_")
    e_key = end_state.lower().replace(" ", "_").replace("-", "_")

    errors = []
    if s_key not in METABOLISM_COORDINATES:
        errors.append(f"Unknown start state '{start_state}'")
    if e_key not in METABOLISM_COORDINATES:
        errors.append(f"Unknown end state '{end_state}'")
    if errors:
        return json.dumps({
            "error": errors,
            "available_states": list(METABOLISM_COORDINATES.keys()),
        }, indent=2)

    state_a = METABOLISM_COORDINATES[s_key]
    state_b = METABOLISM_COORDINATES[e_key]

    trajectory = _metabolism_cosine_interpolation(state_a, state_b, num_steps)

    # Compute total Euclidean distance
    vec_a = np.array([state_a[p] for p in METABOLISM_PARAMETER_NAMES])
    vec_b = np.array([state_b[p] for p in METABOLISM_PARAMETER_NAMES])
    total_distance = float(np.linalg.norm(vec_b - vec_a))

    # Per-parameter deltas
    deltas = {p: round(state_b[p] - state_a[p], 4) for p in METABOLISM_PARAMETER_NAMES}

    return json.dumps({
        "start_state": s_key,
        "end_state": e_key,
        "num_steps": num_steps,
        "total_distance": round(total_distance, 6),
        "parameter_deltas": deltas,
        "parameter_names": METABOLISM_PARAMETER_NAMES,
        "trajectory": trajectory,
    }, indent=2)


# ============================================================
# PHASE 2.7 TOOLS
# ============================================================

@mcp.tool(
    name="get_metabolism_visual_types",
    annotations={
        "title": "List Metabolism Visual Vocabulary Types",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def get_metabolism_visual_types() -> str:
    """List all visual vocabulary types with coordinates and keywords.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Returns the complete visual vocabulary catalog used by the attractor
    prompt generator. Each type represents a region of the 5D Metabolism
    morphospace with image-generation-ready keywords.

    Five visual types spanning Metabolism morphospace:
      capsule_cluster     — Nakagin plug-in module aesthetic
      megastructure_spine — Tokyo Bay Plan monumental axis
      biomorphic_marine   — Marine City oceanic habitation
      helical_organism    — Helix City DNA-spiral tower
      suspended_canopy    — Clusters in the Air / Expo Plaza

    Returns:
        JSON with all visual types, coordinates, keywords, and optical properties
    """
    out = {}
    for type_id, vtype in METABOLISM_VISUAL_TYPES.items():
        out[type_id] = {
            "coordinates": vtype["coordinates"],
            "keywords": vtype["keywords"],
            "keyword_count": len(vtype["keywords"]),
            "optical_properties": vtype.get("optical_properties", {}),
        }
    return json.dumps({
        "visual_types": out,
        "count": len(out),
        "parameter_names": METABOLISM_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool(
    name="generate_metabolism_attractor_prompt",
    annotations={
        "title": "Generate Image Prompt from Metabolism Attractor Coordinates",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def generate_metabolism_attractor_prompt(
    canonical_state: Optional[str] = None,
    coordinates: Optional[Dict[str, float]] = None,
    mode: str = "composite",
    strength: float = 1.0,
) -> str:
    """Generate image-generation-ready prompts from 5D Metabolism coordinates.

    Layer 2: Deterministic vocabulary extraction (0 tokens).

    Translates abstract parameter coordinates into concrete Metabolism
    visual vocabulary suitable for Stable Diffusion, ComfyUI, DALL-E,
    or Midjourney. Three output modes:

    - **composite**: Single prompt string combining keywords and geometric
      specifications. Best for direct image generation.
    - **split_keywords**: Categorized keyword lists (visual type, material,
      structural). Best for ComfyUI prompt engineering.
    - **descriptive**: Narrative paragraph prompt. Best for DALL-E / Midjourney.

    Coordinates can be provided directly or derived from a canonical state.

    Args:
        canonical_state: Name of canonical state (alternative to coordinates)
        coordinates: Dict of 5D parameter values {param: 0.0-1.0}
        mode: 'composite', 'split_keywords', or 'descriptive'
        strength: Blending strength 0.0-1.0 (lower = more neutral vocabulary)

    Returns:
        JSON with prompt, nearest visual type, distance, and coordinates
    """
    # Resolve coordinates
    if coordinates:
        coords = {p: float(coordinates.get(p, 0.5)) for p in METABOLISM_PARAMETER_NAMES}
    elif canonical_state:
        key = canonical_state.lower().replace(" ", "_").replace("-", "_")
        if key not in METABOLISM_COORDINATES:
            return json.dumps({
                "error": f"Unknown state '{canonical_state}'",
                "available_states": list(METABOLISM_COORDINATES.keys()),
            }, indent=2)
        coords = dict(METABOLISM_COORDINATES[key])
    else:
        return json.dumps({
            "error": "Provide either canonical_state or coordinates",
            "available_states": list(METABOLISM_COORDINATES.keys()),
            "parameter_names": METABOLISM_PARAMETER_NAMES,
        }, indent=2)

    # Clamp strength
    strength = max(0.0, min(1.0, strength))

    # Find nearest visual type
    type_id, dist, keywords, optical = _metabolism_nearest_visual_type(coords)

    # Generate parameter-specific descriptors
    param_descriptors = []
    og = coords["organic_geometric"]
    if og < 0.3:
        param_descriptors.append("biomorphic organic growth form")
    elif og > 0.7:
        param_descriptors.append("modular geometric grid composition")
    else:
        param_descriptors.append("hybrid form between organic and geometric")

    perm = coords["permanence"]
    if perm < 0.3:
        param_descriptors.append("ephemeral temporary architecture")
    elif perm > 0.7:
        param_descriptors.append("monumental permanent structural presence")

    sd = coords["structural_density"]
    if sd < 0.3:
        param_descriptors.append("open void-dominant lattice with sky visible through")
    elif sd > 0.7:
        param_descriptors.append("dense monolithic structural mass")

    sm = coords["scale_magnitude"]
    if sm < 0.3:
        param_descriptors.append("intimate capsule-scale dwelling")
    elif sm > 0.7:
        param_descriptors.append("megastructure at territorial urban scale")

    gv = coords["growth_vitality"]
    if gv < 0.3:
        param_descriptors.append("skeletal ruin with exposed structural frame")
    elif gv > 0.7:
        param_descriptors.append("actively growing with modules being added")

    # Apply strength blending (lower strength = fewer keywords)
    n_kw = max(2, int(len(keywords) * strength))
    selected_keywords = keywords[:n_kw]

    if mode == "composite":
        parts = list(selected_keywords) + param_descriptors
        prompt = ", ".join(parts)
        return json.dumps({
            "mode": "composite",
            "prompt": prompt,
            "nearest_visual_type": type_id,
            "type_distance": round(dist, 4),
            "coordinates": coords,
        }, indent=2)

    elif mode == "split_keywords":
        return json.dumps({
            "mode": "split_keywords",
            "visual_type": {
                "type_id": type_id,
                "distance": round(dist, 4),
                "keywords": selected_keywords,
            },
            "parameter_descriptors": param_descriptors,
            "optical_properties": optical,
            "coordinates": coords,
        }, indent=2)

    elif mode == "descriptive":
        # Build narrative paragraph
        type_label = type_id.replace("_", " ").title()
        narrative = (
            f"A {type_label} composition in the Japanese Metabolism architectural idiom. "
            + " ".join(selected_keywords[:3]) + ". "
            + " ".join(param_descriptors) + ". "
        )
        if optical:
            palette = optical.get("dominant_palette", [])
            if palette:
                narrative += f"Dominant palette: {', '.join(palette)}. "
            light = optical.get("light_behavior", "")
            if light:
                narrative += f"Light: {light}. "
            surface = optical.get("surface_quality", "")
            if surface:
                narrative += f"Surface: {surface}."

        return json.dumps({
            "mode": "descriptive",
            "prompt": narrative.strip(),
            "nearest_visual_type": type_id,
            "type_distance": round(dist, 4),
            "coordinates": coords,
        }, indent=2)

    else:
        return json.dumps({
            "error": f"Unknown mode '{mode}'",
            "available_modes": ["composite", "split_keywords", "descriptive"],
        }, indent=2)


# ============================================================
# TIER 4D: DOMAIN REGISTRY CONFIG
# ============================================================

@mcp.tool(
    name="get_metabolism_domain_registry_config",
    annotations={
        "title": "Get Metabolism Domain Registry Config for Tier 4D",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def get_metabolism_domain_registry_config() -> str:
    """Return Tier 4D integration configuration for compositional limit cycles.

    Layer 1: Pure reference (0 tokens).

    Exports the complete domain registration data needed by the Tier 4D
    emergent attractor discovery system:
    - Domain identity and parameter space
    - All preset configurations with periods
    - Canonical state coordinates
    - Visual vocabulary for prompt generation
    - Predicted emergent attractors with basin size estimates

    Returns:
        JSON with complete domain registry configuration
    """
    # Build preset configs for Tier 4D
    preset_configs = {}
    for name, cfg in METABOLISM_RHYTHMIC_PRESETS.items():
        preset_configs[name] = {
            "period": cfg["period"],
            "state_a": cfg["state_a"],
            "state_b": cfg["state_b"],
            "pattern": cfg["pattern"],
            "state_a_coords": METABOLISM_COORDINATES[cfg["state_a"]],
            "state_b_coords": METABOLISM_COORDINATES[cfg["state_b"]],
        }

    periods = sorted(set(c["period"] for c in METABOLISM_RHYTHMIC_PRESETS.values()))

    return json.dumps({
        "domain_id": "metabolism",
        "display_name": "Japanese Metabolism Architecture",
        "mcp_server": "metabolism_mcp",
        "version": "2.7.0",
        "parameter_names": METABOLISM_PARAMETER_NAMES,
        "parameter_count": len(METABOLISM_PARAMETER_NAMES),
        "canonical_states": list(METABOLISM_COORDINATES.keys()),
        "state_count": len(METABOLISM_COORDINATES),
        "state_coordinates": METABOLISM_COORDINATES,
        "presets": preset_configs,
        "preset_count": len(preset_configs),
        "periods": periods,
        "visual_types": {
            tid: {
                "coordinates": vt["coordinates"],
                "keywords": vt["keywords"],
            }
            for tid, vt in METABOLISM_VISUAL_TYPES.items()
        },
        "visual_type_count": len(METABOLISM_VISUAL_TYPES),
        "tier_4d_compatibility": {
            "forced_orbit_ready": True,
            "domain_registry_ready": True,
            "attractor_prompt_ready": True,
        },
        "emergent_attractor_predictions": {
            "strong_sync_periods": {
                "30": {
                    "partners": ["microscopy", "diatom", "heraldic"],
                    "mechanism": "3-domain LCM lock",
                    "predicted_basin": 0.08,
                },
                "18": {
                    "partners": ["nuclear", "catastrophe", "diatom"],
                    "mechanism": "3-domain LCM lock",
                    "predicted_basin": 0.06,
                },
                "20": {
                    "partners": ["microscopy", "catastrophe", "diatom"],
                    "mechanism": "3-domain LCM lock",
                    "predicted_basin": 0.06,
                },
            },
            "gap_fillers": {
                "14": {
                    "gap": "12-15",
                    "mechanism": "novel gap-filler",
                    "predicted_basin": 0.04,
                },
                "26": {
                    "gap": "25-30",
                    "mechanism": "novel gap-filler",
                    "predicted_basin": 0.04,
                },
            },
            "novel_lcm_harmonics": [42, 60, 84, 126, 180, 210, 390, 660],
        },
    }, indent=2)


@mcp.tool(
    name="get_metabolism_server_info",
    annotations={
        "title": "Get Metabolism MCP Server Info",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def get_metabolism_server_info() -> str:
    """Get server metadata, capabilities, and Phase 2.6/2.7 status.

    Layer 1: Pure reference (0 tokens).

    Returns comprehensive information about the Metabolism MCP server
    including all tools, parameter space, canonical states, rhythmic
    presets, and visual vocabulary.

    Returns:
        JSON with complete server capability summary
    """
    periods = sorted(set(c["period"] for c in METABOLISM_RHYTHMIC_PRESETS.values()))
    preset_summary = {}
    for name, cfg in METABOLISM_RHYTHMIC_PRESETS.items():
        preset_summary[name] = {
            "period": cfg["period"],
            "pattern": cfg["pattern"],
            "states": f"{cfg['state_a']} ↔ {cfg['state_b']}",
        }

    return json.dumps({
        "server": "metabolism_mcp",
        "description": (
            "Japanese Metabolism architectural movement (1960-) decomposed into "
            "composable visual parameters with rhythmic dynamics and attractor "
            "visualization prompt generation"
        ),
        "version": "2.7.0",
        "reference_architects": [
            "Kurokawa", "Kikutake", "Tange", "Maki", "Isozaki"
        ],
        "layers": {
            "layer_1": "Deterministic taxonomy (8 categorical dimensions)",
            "layer_2": "5D continuous morphospace + rhythmic computation",
            "layer_3": "Creative synthesis prompt assembly",
        },
        "categorical_taxonomy": {
            "dimensions": 8,
            "dimension_names": [
                "structural_grammar", "temporal_layer", "morphological_mode",
                "scale_register", "growth_pattern", "density_porosity",
                "metabolic_phase", "material_expression",
            ],
            "canonical_works": len(CANONICAL_WORKS),
        },
        "parameter_space": {
            "dimensions": 5,
            "parameters": METABOLISM_PARAMETER_NAMES,
            "bounds": [0.0, 1.0],
            "canonical_states": len(METABOLISM_COORDINATES),
            "state_names": list(METABOLISM_COORDINATES.keys()),
        },
        "phase_2_6_rhythmic": {
            "enabled": True,
            "presets": preset_summary,
            "all_periods": periods,
            "tools": [
                "list_metabolism_rhythmic_presets",
                "apply_metabolism_rhythmic_preset",
                "compute_metabolism_trajectory",
            ],
        },
        "phase_2_7_visualization": {
            "enabled": True,
            "visual_types": list(METABOLISM_VISUAL_TYPES.keys()),
            "visual_type_count": len(METABOLISM_VISUAL_TYPES),
            "prompt_modes": ["composite", "split_keywords", "descriptive"],
            "tools": [
                "get_metabolism_visual_types",
                "generate_metabolism_attractor_prompt",
            ],
        },
        "tier_4d_composition": {
            "compatible": True,
            "domain_id": "metabolism",
            "tools": [
                "get_metabolism_coordinates",
                "get_metabolism_domain_registry_config",
            ],
        },
    }, indent=2)


# Entry point for FastMCP Cloud deployment
# Returns server object — Cloud handles event loop
def create_server():
    return mcp


if __name__ == "__main__":
    mcp.run()
