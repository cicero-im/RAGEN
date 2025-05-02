from .base import BasePolicy
import secrets

class FixedPolicy(BasePolicy):
    def select_action(self, observation, env=None):
        return secrets.choice(env.get_all_actions())
