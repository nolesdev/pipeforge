from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

@dataclass
class Step:
    name: str
    run: Optional[str] = None
    uses: Optional[str] = None
    with_args: Dict[str, Any] = field(default_factory=dict)
    env: Dict[str, str] = field(default_factory=dict)

@dataclass
class Job:
    id: str
    name: str
    runs_on: str = "ubuntu-latest"
    needs: List[str] = field(default_factory=list)
    steps: List[Step] = field(default_factory=list)
    env: Dict[str, str] = field(default_factory=dict)
    image: Optional[str] = None # For GitLab/Docker

@dataclass
class Pipeline:
    name: str
    on_events: List[str] = field(default_factory=lambda: ["push"])
    jobs: List[Job] = field(default_factory=list)
    env: Dict[str, str] = field(default_factory=dict)

    def to_dict(self):
        return {
            "name": self.name,
            "on": self.on_events,
            "jobs": [
                {
                    "id": j.id,
                    "name": j.name,
                    "runs-on": j.runs_on,
                    "needs": j.needs,
                    "steps": [
                        {
                            k: v for k, v in {
                                "name": s.name,
                                "run": s.run,
                                "uses": s.uses,
                                "with": s.with_args,
                                "env": s.env
                            }.items() if v
                        } for s in j.steps
                    ]
                } for j in self.jobs
            ]
        }
