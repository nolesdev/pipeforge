import yaml
from ..models import Pipeline, Job, Step

def parse_github_actions(yaml_content: str) -> Pipeline:
    data = yaml.safe_load(yaml_content) or {}
    
    name = data.get("name", "Untitled Pipeline")
    on_events = data.get("on", ["push"])
    if isinstance(on_events, str):
        on_events = [on_events]
    elif isinstance(on_events, dict):
        on_events = list(on_events.keys())
        
    pipeline = Pipeline(name=name, on_events=on_events, env=data.get("env", {}))
    
    for job_id, job_data in data.get("jobs", {}).items():
        job = Job(
            id=job_id,
            name=job_data.get("name", job_id),
            runs_on=job_data.get("runs-on", "ubuntu-latest"),
            env=job_data.get("env", {})
        )
        needs = job_data.get("needs", [])
        job.needs = [needs] if isinstance(needs, str) else needs
        
        for step_data in job_data.get("steps", []):
            step = Step(
                name=step_data.get("name", "Unnamed step"),
                run=step_data.get("run"),
                uses=step_data.get("uses"),
                with_args=step_data.get("with", {}),
                env=step_data.get("env", {})
            )
            job.steps.append(step)
            
        pipeline.jobs.append(job)
        
    return pipeline
