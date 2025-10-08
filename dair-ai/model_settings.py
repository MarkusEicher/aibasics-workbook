# ------------------------------------------------------------------
# All Gemini‑compatible settings (defaults are taken from the API docs)
# ------------------------------------------------------------------
DEFAULT_SETTINGS = {
    # Prompt‑level controls
    "temperature": 0.7,          # 0.0 – 1.0
    "top_p": 0.9,                # 0.0 – 1.0
    "top_k": None,               # int (optional)
    "presence_penalty": 0.0,     # -2.0 – 2.0
    "frequency_penalty": 0.0,    # -2.0 – 2.0
    "max_output_tokens": 1024,   # int (optional)
    "stop_sequences": None,      # list of strings (optional)

    # Thought‑process / safety controls
    "thinking_budget": 0,        # int (tokens)
    "safety_settings": None,     # list of SafetySetting objects (optional)

    # System‑instruction / response‑format controls
    "system_instruction": None,  # string or list of strings (optional)
}

# ------------------------------------------------------------------
# Default OpenAI settings (mirrors the behaviour of the Gemini defaults)
DEFAULT_SETTINGS_OPENAI = {
    "temperature": 1.0,
    "top_p": 1.0,
    "max_tokens": 1024,
    "presence_penalty": 0.0,
    "frequency_penalty": 0.0,
    "stop": None,
    "model": "gpt-4o-mini",
}

# ------------------------------------------------------------------
# 1️⃣  Gemini (existing) – unchanged
# ------------------------------------------------------------------
def print_model_settings(**kwargs):
    """
    Print the current Gemini settings.  If keyword arguments are supplied,
    they are merged into the current defaults for printing only.
    """
    settings = get_model_settings(**kwargs)
    _print_settings(settings, "Gemini")

def get_model_settings(**kwargs):
    """
    Return the current Gemini settings, optionally overridden by kwargs.
    """
    settings = DEFAULT_SETTINGS.copy()
    settings.update(kwargs)
    return settings

def set_model_settings(**kwargs):
    """
    Update the global DEFAULT_SETTINGS with any number of keyword arguments.
    """
    invalid_keys = set(kwargs) - set(DEFAULT_SETTINGS)
    if invalid_keys:
        raise KeyError(f"Unknown setting(s): {', '.join(invalid_keys)}")
    DEFAULT_SETTINGS.update(kwargs)
    return DEFAULT_SETTINGS

# ------------------------------------------------------------------
# 2️⃣  OpenAI – new default settings
# ------------------------------------------------------------------

# ------------------------------------------------------------------
# 3️⃣  Helper: print settings (generic)
# ------------------------------------------------------------------
def _print_settings(settings_dict, provider_name):
    """
    Generic helper that prints any settings dictionary in a nicely
    formatted way.  It is used by both Gemini and OpenAI wrappers.
    """
    print(f"\n{provider_name} settings:")
    for key, value in settings_dict.items():
        print(f"  {key:20} : {value}")
    print()

# ------------------------------------------------------------------
# 4️⃣  Gemini wrappers (unchanged)
# ------------------------------------------------------------------
# ...existing code...

# ------------------------------------------------------------------
# 5️⃣  OpenAI wrappers
# ------------------------------------------------------------------
def print_openai_settings(**kwargs):
    """
    Print the current OpenAI settings.  Keyword arguments are merged
    into the defaults for printing only.
    """
    settings = get_openai_settings(**kwargs)
    _print_settings(settings, "OpenAI")

def get_openai_settings(**kwargs):
    """
    Return the current OpenAI settings, optionally overridden by kwargs.
    """
    settings = DEFAULT_SETTINGS_OPENAI.copy()
    settings.update(kwargs)
    return settings

def set_openai_settings(**kwargs):
    """
    Update the global DEFAULT_SETTINGS_OPENAI with any number of keyword
    arguments.
    """
    invalid_keys = set(kwargs) - set(DEFAULT_SETTINGS_OPENAI)
    if invalid_keys:
        raise KeyError(f"Unknown setting(s): {', '.join(invalid_keys)}")
    DEFAULT_SETTINGS_OPENAI.update(kwargs)
    return DEFAULT_SETTINGS_OPENAI

# ------------------------------------------------------------------
# 6️⃣  Exported names
# ------------------------------------------------------------------
__all__ = [
    "DEFAULT_SETTINGS",
    "print_model_settings",
    "get_model_settings",
    "set_model_settings",
    "DEFAULT_SETTINGS_OPENAI",
    "print_openai_settings",
    "get_openai_settings",
    "set_openai_settings",
]