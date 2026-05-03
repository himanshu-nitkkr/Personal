"""
Nifty FnO Trading System — v1 Config Loader
Reads config.yaml and validates all parameters on startup.
"""

import yaml
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config.yaml"

# Validation rules: (type, min, max) — None means no bound
VALIDATION_RULES = {
    "regime.daily_sma_period":    (int, 1, None),
    "regime.daily_ema_fast":      (int, 1, None),
    "regime.daily_ema_slow":      (int, 1, None),
    "regime.intraday_ema_period": (int, 1, None),

    "entry.pullback_buffer":      (int, 0, 100),
    "entry.entry_buffer":         (int, 0, 200),
    "entry.death_wait":           (int, 1, 50),

    "exit.per_trade_sl":          (int, 1000, 50000),
    "exit.per_trade_target":      (int, 1000, 50000),
    "exit.daily_profit_target":   (int, 1000, 200000),
    "exit.max_daily_loss":        (int, 1000, 200000),
    "exit.max_tries":             (int, 1, 10),

    "sizing.lots":                (int, 1, 50),
    "sizing.lot_size":            (int, 1, 500),

    "strike.strike_gap":          (int, 1, 500),
    "strike.vix_high_threshold":  (int, 1, 100),
    "strike.vix_mid_threshold":   (int, 1, 100),
    "strike.otm_offset_high_vix": (int, 0, 2000),
    "strike.otm_offset_mid_vix":  (int, 0, 2000),
    "strike.otm_offset_low_vix":  (int, 0, 2000),

    "hedge.distance":             (int, 100, 5000),
    "hedge.round_to_nearest":     (int, 50, 5000),
}

VALID_DAYS = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}


def _get_nested(data: dict, dotted_key: str):
    """Get a value from nested dict using 'section.key' notation."""
    keys = dotted_key.split(".")
    val = data
    for k in keys:
        if not isinstance(val, dict) or k not in val:
            raise KeyError(f"Missing config key: {dotted_key}")
        val = val[k]
    return val


def validate(config: dict) -> list[str]:
    """Validate config and return list of errors. Empty list = valid."""
    errors = []

    # Validate typed numeric fields
    for key, (expected_type, min_val, max_val) in VALIDATION_RULES.items():
        try:
            val = _get_nested(config, key)
        except KeyError as e:
            errors.append(str(e))
            continue

        if not isinstance(val, (int, float)):
            errors.append(f"{key}: expected number, got {type(val).__name__} ({val!r})")
            continue

        if min_val is not None and val < min_val:
            errors.append(f"{key}: {val} is below minimum {min_val}")
        if max_val is not None and val > max_val:
            errors.append(f"{key}: {val} is above maximum {max_val}")

    # Validate EMA fast < slow
    try:
        fast = _get_nested(config, "regime.daily_ema_fast")
        slow = _get_nested(config, "regime.daily_ema_slow")
        if isinstance(fast, int) and isinstance(slow, int) and fast >= slow:
            errors.append(f"regime.daily_ema_fast ({fast}) must be less than regime.daily_ema_slow ({slow})")
    except KeyError:
        pass  # already caught above

    # Validate VIX thresholds ordering
    try:
        mid = _get_nested(config, "strike.vix_mid_threshold")
        high = _get_nested(config, "strike.vix_high_threshold")
        if isinstance(mid, int) and isinstance(high, int) and mid >= high:
            errors.append(f"strike.vix_mid_threshold ({mid}) must be less than strike.vix_high_threshold ({high})")
    except KeyError:
        pass

    # Validate per_trade_sl <= max_daily_loss
    try:
        sl = _get_nested(config, "exit.per_trade_sl")
        max_loss = _get_nested(config, "exit.max_daily_loss")
        if isinstance(sl, int) and isinstance(max_loss, int) and sl > max_loss:
            errors.append(f"exit.per_trade_sl ({sl}) cannot exceed exit.max_daily_loss ({max_loss})")
    except KeyError:
        pass

    # Validate no-trade days
    try:
        days = _get_nested(config, "no_trade.days")
        if not isinstance(days, list):
            errors.append(f"no_trade.days: expected list, got {type(days).__name__}")
        else:
            for d in days:
                if d not in VALID_DAYS:
                    errors.append(f"no_trade.days: invalid day '{d}'. Must be one of {VALID_DAYS}")
    except KeyError:
        errors.append("Missing config key: no_trade.days")

    # Validate blocked_dates format
    try:
        dates = _get_nested(config, "no_trade.blocked_dates")
        if dates is None:
            pass  # empty list in YAML can be None
        elif isinstance(dates, list):
            for d in dates:
                if not isinstance(d, str):
                    errors.append(f"no_trade.blocked_dates: expected string date, got {type(d).__name__} ({d!r})")
        else:
            errors.append(f"no_trade.blocked_dates: expected list, got {type(dates).__name__}")
    except KeyError:
        errors.append("Missing config key: no_trade.blocked_dates")

    return errors


class Config:
    """Immutable config object. Access parameters as attributes."""

    def __init__(self, config: dict):
        self._raw = config

        # Regime
        self.daily_sma_period = config["regime"]["daily_sma_period"]
        self.daily_ema_fast = config["regime"]["daily_ema_fast"]
        self.daily_ema_slow = config["regime"]["daily_ema_slow"]
        self.intraday_ema_period = config["regime"]["intraday_ema_period"]

        # Entry
        self.pullback_buffer = config["entry"]["pullback_buffer"]
        self.entry_buffer = config["entry"]["entry_buffer"]
        self.death_wait = config["entry"]["death_wait"]

        # Exit
        self.per_trade_sl = config["exit"]["per_trade_sl"]
        self.per_trade_target = config["exit"]["per_trade_target"]
        self.daily_profit_target = config["exit"]["daily_profit_target"]
        self.max_daily_loss = config["exit"]["max_daily_loss"]
        self.max_tries = config["exit"]["max_tries"]

        # Sizing
        self.lots = config["sizing"]["lots"]
        self.lot_size = config["sizing"]["lot_size"]
        self.quantity = self.lots * self.lot_size

        # Strike
        self.strike_gap = config["strike"]["strike_gap"]
        self.vix_high_threshold = config["strike"]["vix_high_threshold"]
        self.vix_mid_threshold = config["strike"]["vix_mid_threshold"]
        self.otm_offset_high_vix = config["strike"]["otm_offset_high_vix"]
        self.otm_offset_mid_vix = config["strike"]["otm_offset_mid_vix"]
        self.otm_offset_low_vix = config["strike"]["otm_offset_low_vix"]

        # Hedge
        self.hedge_distance = config["hedge"]["distance"]
        self.hedge_round_to = config["hedge"]["round_to_nearest"]

        # No-trade
        self.no_trade_days = config["no_trade"]["days"]
        self.blocked_dates = config["no_trade"]["blocked_dates"] or []

    def __repr__(self):
        return f"Config(quantity={self.quantity}, sl={self.per_trade_sl}, target={self.per_trade_target})"


def load_config(path: Path = CONFIG_PATH) -> Config:
    """Load and validate config from YAML file. Raises ValueError on invalid config."""
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path, "r") as f:
        raw = yaml.safe_load(f)

    errors = validate(raw)
    if errors:
        error_msg = "\n".join(f"  - {e}" for e in errors)
        raise ValueError(f"Config validation failed:\n{error_msg}")

    return Config(raw)


if __name__ == "__main__":
    cfg = load_config()
    print(f"Config loaded successfully: {cfg}")
    print(f"  Quantity: {cfg.quantity}")
    print(f"  Per-trade SL: {cfg.per_trade_sl}")
    print(f"  Per-trade target: {cfg.per_trade_target}")
    print(f"  Daily target: {cfg.daily_profit_target}")
    print(f"  Max daily loss: {cfg.max_daily_loss}")
    print(f"  No-trade days: {cfg.no_trade_days}")
    print(f"  Blocked dates: {cfg.blocked_dates}")
