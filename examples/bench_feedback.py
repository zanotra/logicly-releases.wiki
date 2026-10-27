import importlib.util
from pathlib import Path

import logicly


model_path = Path(__file__).parent / "models" / "motor_feedback.py"
spec = importlib.util.spec_from_file_location("motor_feedback", model_path)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Cannot load model at {model_path}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

bench = logicly.bench.create(module.MotorFeedback(), initialValues={"Motor.Sts.Running": False})
logicly.bench.advance(bench, 0)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is False

logicly.bench.setValues(bench, {"Motor.Sts.Running": True})
logicly.bench.advance(bench, 0.1)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is False
logicly.bench.advance(bench, 0.2)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is True

logicly.bench.setValues(bench, {"Motor.Sts.Running": False})
logicly.bench.advance(bench, 0.1)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is False
print(
    f"Feedback delay and stop checked at t={bench.timeSeconds:.1f}s; "
    f"{bench.writeTurnCount} writing turns"
)
