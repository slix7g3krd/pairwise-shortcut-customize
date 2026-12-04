import pytest
import desktop.shortcut as mod

CASES = [
    ("sct_rebind", (1,)),
    ("sct_conflict_priority", (1,)),
    ("sct_focus_mute", (1,)),
    ("sct_persist", (1,)),
    ("sct_duplicate_hint", (1,)),
    ("sct_broadcast", (1,)),
    ("load_shortcut", (1,)),
    ("build_shortcut", (1,)),
    ("render_shortcut", (1,)),
    ("validate_shortcut", (1,)),
    ("metrics_shortcut", (1,)),
    ("audit_shortcut", (1,)),
    ("fallback_shortcut", (1,)),
    ("determinism_shortcut", (1,)),
    ("replay_shortcut", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
