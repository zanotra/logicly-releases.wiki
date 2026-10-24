import importlib.util
from pathlib import Path

import logicly


model_path = Path(__file__).parent / "tests" / "models" / "motor_feedback.py"
spec = importlib.util.spec_from_file_location("motor_feedback", model_path)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Cannot load model at {model_path}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

bench = logicly.bench(module.MotorFeedback(), tags={"Motor.Sts.Running": False})
bench.advance(0)
assert bench.value("SIM_MotorFeedback") is False

bench.set({"Motor.Sts.Running": True})
bench.advance(0.1)
assert bench.value("SIM_MotorFeedback") is False
bench.advance(0.2)
assert bench.value("SIM_MotorFeedback") is True

bench.set({"Motor.Sts.Running": False})
bench.advance(0.1)
assert bench.value("SIM_MotorFeedback") is False
print(f"Feedback delay and stop checked at t={bench.t:.1f}s; {bench.writes} writing turns")
