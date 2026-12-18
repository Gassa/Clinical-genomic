"""
sgs_models.py — SenGenoScope
Single place for the Claude model names.

Models are retired regularly by Anthropic. To switch model without touching the code,
set these variables in Render → Environment:
  SGS_MODEL_MAIN  (agents, clinical reasoning)      default: claude-sonnet-5-5
  SGS_MODEL_FAST  (short tasks, summaries)          default: claude-haiku-5-5
  SGS_MODEL_TOP   (long, complex analyses)          default: claude-opus-5-5

If a model is refused as "not found" (retired), the call is retried automatically
with the next model of the same family in the fallback list.
"""
import os
import logging

MODEL_MAIN = os.environ.get("SGS_MODEL_MAIN", "claude-sonnet-5-5")
MODEL_FAST = os.environ.get("SGS_MODEL_FAST", "claude-haiku-5-5")
MODEL_TOP = os.environ.get("SGS_MODEL_TOP", "claude-opus-5-5")

_FALLBACKS = {
    "main": [MODEL_MAIN, "claude-sonnet-5-5", "claude-sonnet-5", "claude-sonnet-4-6"],
    "fast": [MODEL_FAST, "claude-haiku-5-5", "claude-sonnet-5-5", "claude-sonnet-5"],
    "top":  [MODEL_TOP, "claude-opus-5-5", "claude-opus-5", "claude-sonnet-5-5"],
}


def _family(model):
    m = (model or "").lower()
    if "haiku" in m:
        return "fast"
    if "opus" in m:
        return "top"
    return "main"


def _chain(model):
    seen, out = set(), []
    for m in [model] + _FALLBACKS[_family(model)]:
        if m and m not in seen:
            seen.add(m)
            out.append(m)
    return out


def _is_model_not_found(err):
    txt = str(err).lower()
    return "not_found" in txt and "model" in txt


def install_model_fallback():
    """Wrap anthropic Messages.create / .stream so a retired model is replaced automatically."""
    try:
        import anthropic
        from anthropic.resources.messages import Messages
    except Exception as e:  # anthropic not installed
        logging.warning(f"[models] fallback not installed: {e}")
        return

    def _wrap(orig):
        if getattr(orig, "_sgs_fallback", False):
            return orig

        def wrapped(self, *args, **kwargs):
            chain = _chain(kwargs.get("model", MODEL_MAIN))
            last_err = None
            for m in chain:
                kwargs["model"] = m
                try:
                    return orig(self, *args, **kwargs)
                except anthropic.NotFoundError as e:
                    if not _is_model_not_found(e):
                        raise
                    logging.warning(f"[models] {m} unavailable, trying next model")
                    last_err = e
            raise last_err

        wrapped._sgs_fallback = True
        return wrapped

    Messages.create = _wrap(Messages.create)
    Messages.stream = _wrap(Messages.stream)
