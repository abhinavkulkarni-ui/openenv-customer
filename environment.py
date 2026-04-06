from models import SupportObservation, StepResult
from tasks import get_task_data, evaluate_action

class SupportTriageEnv:
    def __init__(self, difficulty="easy"):
        self.difficulty = difficulty

    async def reset(self):
        self.queue = get_task_data(self.difficulty)
        self.index = 0
        self.score = 0.0
        self.max_score = len(self.queue)
        return StepResult(observation=self.state(), reward=0.0, done=False, info={})

    def state(self):
        ticket = self.queue[self.index] if self.index < len(self.queue) else None
        return SupportObservation(
            current_ticket=ticket,
            tickets_remaining=len(self.queue) - self.index,
            last_action_feedback="ok"
        )

    async def step(self, action):
        if self.index >= len(self.queue):
            return StepResult(observation=self.state(), reward=1.0, done=True, info={})

        ticket = self.queue[self.index]
        r = evaluate_action(ticket, action.action_type, action.target_department)

        self.score += r
        self.index += 1
        done = self.index >= len(self.queue)

        norm = self.score / self.max_score if self.max_score > 0 else 0.0

        return StepResult(observation=self.state(), reward=norm, done=done, info={})