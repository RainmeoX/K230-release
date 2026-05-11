from .qrcode import detect as qrcode_detect
from .triangle import detect as triangle_detect
from .circle import detect as circle_detect
from .rectangle import detect as rectangle_detect

__all__ = ['qrcode', 'triangle', 'circle', 'rectangle']

import sys
import importlib

for name in __all__:
    module = importlib.import_module(f'.{name}', __name__)
    sys.modules[f'{__name__}.{name}'] = module
    setattr(sys.modules[__name__], name, module)