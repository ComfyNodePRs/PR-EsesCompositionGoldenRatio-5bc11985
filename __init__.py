# Import the class from the renamed file
from .composition_golden_ratio import EsesCompositionGoldenRatio

# Update the mappings to use the new class name and display name
NODE_CLASS_MAPPINGS = {
    "EsesCompositionGoldenRatio": EsesCompositionGoldenRatio
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "EsesCompositionGoldenRatio": "Eses Composition Golden Ratio"
}

WEB_DIRECTORY = "web"

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']