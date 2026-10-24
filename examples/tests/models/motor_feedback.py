import logicly


class MotorFeedback(logicly.Model):
    watch = ("Motor.Sts.Running",)
    tags = (logicly.Tag("SIM_MotorFeedback", "BOOL"),)
    interval = 0.1

    def setup(self, turn):
        self.running_for = 0.0

    def tick(self, turn):
        running = turn.value("Motor.Sts.Running")
        if running is None:
            raise RuntimeError("Motor.Sts.Running has no current value")
        self.running_for = self.running_for + turn.dt if running else 0.0
        turn.write("SIM_MotorFeedback", self.running_for >= 0.2)
