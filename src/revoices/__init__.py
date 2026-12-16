try:
    from importlib.metadata import version
except ImportError:
    from importlib_metadata import version  # For Python <3.8

__version__ = version("revoices")


from .tts import RevoicesTTS
from .vc import RevoicesVC
from .mtl_tts import RevoicesMultilingualTTS, SUPPORTED_LANGUAGES