"""Compatibility entry point for :mod:`samstag.web.feedback`."""
import sys

from samstag.web import feedback as web_feedback


sys.modules[__name__] = web_feedback
