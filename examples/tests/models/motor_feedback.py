import logicly


class MotorFeedback(logicly.model.Model):
    watchTags = ("Motor.Sts.Running",)
    ownedTags = (logicly.model.TagDeclaration("SIM_MotorFeedback", "BOOL"),)
    intervalSeconds = 0.1

    def setup(self, turn):
        self.runningFor = 0.0

    def tick(self, turn):
        running = logicly.model.requireValue(turn, "Motor.Sts.Running")
        self.runningFor = self.runningFor + turn.deltaSeconds if running else 0.0
        logicly.model.write(turn, {"SIM_MotorFeedback": self.runningFor >= 0.2})
