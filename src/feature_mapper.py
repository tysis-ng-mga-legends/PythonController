from typing import Any, Dict, List

# Exact index order matches Clean_L4_14 contract (indices 0-13)
GO_TO_MODEL_FEATURE_MAP: Dict[str, str] = {
    "PayloadLenMean": "payload_len_mean",        # idx 0
    "PayloadLenStd": "payload_len_std",          # idx 1
    "PayloadLenMin": "payload_len_min",          # idx 2
    "PayloadLenMax": "payload_len_max",          # idx 3
    "PayloadLenCV": "payload_len_cv",            # idx 4
    "IatMean": "iat_mean",                       # idx 5
    "IatStd": "iat_std",                         # idx 6
    "IatMin": "iat_min",                         # idx 7
    "IatMax": "iat_max",                         # idx 8
    "IatCV": "iat_cv",                           # idx 9
    "FwdPackets": "fwd_packets",                 # idx 10
    "FwdPayloadBytes": "fwd_payload_bytes",      # idx 11
    "RevPayloadBytes": "rev_payload_bytes",      # idx 12
    "DirNormAsymBytes": "dir_norm_asym_bytes",   # idx 13
}

FEATURE_NAMES: List[str] = list(GO_TO_MODEL_FEATURE_MAP.values())


def map_features(raw_features: Dict[str, Any]) -> Dict[str, float]:
    """Translates Go PascalCase feature dictionary to snake_case float key-value pairs."""
    mapped: Dict[str, float] = {}
    for go_key, model_key in GO_TO_MODEL_FEATURE_MAP.items():
        val = raw_features.get(go_key, 0.0)
        try:
            mapped[model_key] = float(val)
        except (ValueError, TypeError):
            mapped[model_key] = 0.0
    return mapped