import logicly
from models.motor_feedback import MotorFeedback

bench = logicly.bench.create(MotorFeedback(), initialValues={"Motor.Sts.Running": False})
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
