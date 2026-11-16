"""Compatibility entry point for samstag.domain.quality."""
import sys

from samstag.domain import quality as domain_quality


# Keep legacy imports and registry patches on the same module state.
sys.modules[__name__] = domain_quality
