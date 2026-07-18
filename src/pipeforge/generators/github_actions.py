import yaml
from ..models import Pipeline

def generate_github_actions(pipeline: Pipeline) -> str:
    out = {
        "name": pipeline.name,
        "on": pipeline.on_events,
    }
    if pipeline.env:
        out["env"] = pipeline.env
        
    jobs_dict = {}
    for job in pipeline.jobs:
        job_def = {
            "runs-on": job.runs_on
        }
        if job.needs:
            job_def["needs"] = job.needs if len(job.needs) > 1 else job.needs[0]
            
        steps_list = []
        for step in job.steps:
            s = {}
            if step.name: s["name"] = step.name
            if step.uses: s["uses"] = step.uses
            if step.run: s["run"] = step.run
            if step.with_args: s["with"] = step.with_args
            if step.env: s["env"] = step.env
            steps_list.append(s)
            
        job_def["steps"] = steps_list
        jobs_dict[job.id] = job_def
        
    out["jobs"] = jobs_dict
    
    # Dump using safe_dump with sort_keys=False
    return yaml.dump(out, sort_keys=False, default_flow_style=False)
