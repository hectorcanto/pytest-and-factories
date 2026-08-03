import dataclasses


@dataclasses.dataclass
class Environment:
    name: str
    base_url: str
    timeout: float


ENVIRONMENTS = [
    Environment(name="prod", base_url="https://api.example.local", timeout=5.0),
    Environment(name="staging", base_url="https://staging.example.local", timeout=15.0),
]