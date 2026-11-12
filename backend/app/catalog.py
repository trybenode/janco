# JANCO FILE DOCUMENTATION
# Purpose: Defines the backend service catalog and canonical extra definitions.
# Why: It groups this functionality for reuse or execution within the project.
# Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
# Imported or linked from: backend/app/engines/pricing_engine.py, backend/app/routes/service_routes.py, backend/app/security/input.py.

"""Shared customer-facing service and extra catalog definitions.

The API owns service labels, available extras, and the pricing configuration
key used for each extra. Clients consume this contract instead of inventing
their own extra names or prices.
"""

from __future__ import annotations

from typing import Any


EXTRA_DEFINITIONS: dict[str, dict[str, Any]] = {
    "kitchen": {"label": "Kitchen", "pricing_mode": "flat", "config_key": "kitchen_extra"},
    "living_room": {"label": "Living room", "pricing_mode": "flat", "config_key": "living_room_extra"},
    "window_cleaning": {"label": "Windows", "pricing_mode": "flat", "config_key": "window_cleaning_extra"},
    "ceiling_fan": {"label": "Ceiling fans", "pricing_mode": "flat", "config_key": "ceiling_fan_extra"},
    "carpet_cleaning": {"label": "Carpets", "pricing_mode": "flat", "config_key": "carpet_cleaning_extra"},
    "refrigerator": {"label": "Refrigerator", "pricing_mode": "flat", "config_key": "refrigerator_extra"},
    "oven": {"label": "Oven", "pricing_mode": "flat", "config_key": "oven_extra"},
    "balcony": {"label": "Balcony", "pricing_mode": "flat", "config_key": "balcony_extra"},
    "exterior_windows": {"label": "Exterior windows", "pricing_mode": "flat", "config_key": "exterior_windows_extra"},
    "wall_cleaning": {"label": "Wall cleaning", "pricing_mode": "flat", "config_key": "wall_cleaning_extra"},
    "post_renovation_dust": {"label": "Post-renovation dust", "pricing_mode": "flat", "config_key": "post_renovation_dust_extra"},
    "interior_windows": {"label": "Interior windows", "pricing_mode": "flat", "config_key": "interior_windows_extra"},
    "paint_speck_removal": {"label": "Paint-speck removal", "pricing_mode": "flat", "config_key": "paint_speck_removal_extra"},
    "cabinet_interiors": {"label": "Cabinet interiors", "pricing_mode": "flat", "config_key": "cabinet_interiors_extra"},
    "ironing": {"label": "Ironing", "pricing_mode": "per_item", "config_key": "laundry_ironing"},
    "delicates": {"label": "Delicates", "pricing_mode": "per_item", "config_key": "laundry_delicates"},
    "express_turnaround": {"label": "Express turnaround", "pricing_mode": "flat", "config_key": "express_turnaround_extra"},
    "wardrobe_organization": {"label": "Wardrobe organization", "pricing_mode": "flat", "config_key": "wardrobe_organization_extra"},
}


SERVICE_EXTRA_KEYS: dict[str, tuple[str, ...]] = {
    "house_cleaning": ("kitchen", "living_room", "window_cleaning", "ceiling_fan", "carpet_cleaning", "refrigerator", "oven"),
    "deep_cleaning": ("oven", "balcony", "exterior_windows", "wall_cleaning"),
    "move_in_cleaning": ("post_renovation_dust", "interior_windows", "refrigerator", "oven"),
    "laundry": ("ironing", "delicates", "express_turnaround", "wardrobe_organization"),
    "post_construction": ("interior_windows", "paint_speck_removal", "cabinet_interiors"),
    "fumigation": (),
}


SERVICE_CATALOG = [
    {
        "id": "house_cleaning",
        "name": "Standard cleaning",
        "description": "A dependable reset for bedrooms, bathrooms, kitchen, and living areas.",
        "price_from": 5000,
        "duration_label": "About 3 hours",
        "inclusions": ["Dusting and mopping", "Bathroom and kitchen surfaces", "Beds, mirrors, and cobwebs"],
        "exclusions": ["Exterior windows", "Heavy lifting", "Hazardous materials"],
        "recommended_supplies": ["Bin liners", "Fresh towels", "Surface-safe disinfectant"],
        "extra_keys": list(SERVICE_EXTRA_KEYS["house_cleaning"]),
        "color": "#d5ef75",
        "available": True,
    },
    {
        "id": "deep_cleaning",
        "name": "Deep cleaning",
        "description": "A more thorough clean for homes that need extra attention and detail.",
        "price_from": 12000,
        "duration_label": "About 5 hours",
        "inclusions": ["Everything in Standard", "Cabinets and appliances", "Hard-to-reach areas"],
        "exclusions": ["Pest treatment", "Biohazard cleanup", "Exterior building work"],
        "recommended_supplies": ["Microfibre cloths", "Degreaser", "Soft scrub pads"],
        "extra_keys": list(SERVICE_EXTRA_KEYS["deep_cleaning"]),
        "color": "#c9d8fa",
        "available": True,
    },
    {
        "id": "move_in_cleaning",
        "name": "Move-in cleaning",
        "description": "Start fresh in a new space with a detailed top-to-bottom clean.",
        "price_from": 22000,
        "duration_label": "About 7 hours",
        "inclusions": ["Empty-home deep clean", "Fixtures and fittings", "Kitchen and bathroom detail"],
        "exclusions": ["Construction repairs", "Waste haulage", "Pest treatment"],
        "recommended_supplies": ["Dust masks", "Heavy-duty bin liners", "Floor protection"],
        "extra_keys": list(SERVICE_EXTRA_KEYS["move_in_cleaning"]),
        "color": "#f7c3a8",
        "available": True,
    },
    {
        "id": "laundry",
        "name": "Laundry & ironing",
        "description": "Keep clothes moving with convenient laundry or ironing support.",
        "price_from": 3500,
        "duration_label": "Scheduled with your janitor",
        "inclusions": ["Sorting and folding", "Careful handling", "Ironing by item count"],
        "exclusions": ["Dry cleaning", "Stain removal guarantee"],
        "recommended_supplies": ["Laundry bags", "Care labels", "Hangers"],
        "extra_keys": list(SERVICE_EXTRA_KEYS["laundry"]),
        "color": "#e5d8fa",
        "available": True,
    },
    {
        "id": "post_construction",
        "name": "Post-construction cleaning",
        "description": "Clear dust, debris, and finishing mess after building or renovation work.",
        "price_from": 18000,
        "duration_label": "About 6 hours",
        "inclusions": ["Fine dust removal", "Floors and surfaces", "Post-work bathroom and kitchen clean"],
        "exclusions": ["Construction repairs", "Waste haulage", "Hazardous materials"],
        "recommended_supplies": ["Dust masks", "Heavy-duty bin liners", "Protective floor covers"],
        "extra_keys": list(SERVICE_EXTRA_KEYS["post_construction"]),
        "color": "#d5ef75",
        "available": True,
    },
]


def extra_catalog_item(key: str, config: dict[str, float]) -> dict[str, Any]:
    definition = EXTRA_DEFINITIONS[key]
    return {
        "key": key,
        "label": definition["label"],
        "pricing_mode": definition["pricing_mode"],
        "price": int(config.get(definition["config_key"], 0)),
        "available": int(config.get(definition["config_key"], 0)) > 0,
    }
