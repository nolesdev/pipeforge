import yaml
from ..models import Pipeline

def generate_gitlab_ci(pipeline: Pipeline) -> str:
    out = {}
    if pipeline.env:
        out["variables"] = pipeline.env
        
    stages = []
    
    for job in pipeline.jobs:
        # Infer stage from needs or just assign a default stage
        stage_name = "build"
        if not stage_name in stages:
            stages.append(stage_name)
            
        job_def = {
            "stage": stage_name,
            "script": []
        }
        
        if job.image:
            job_def["image"] = job.image
            
        if job.needs:
            job_def["needs"] = job.needs
            
        for step in job.steps:
            if step.run:
                # Multi-line script if it contains newlines, but keeping it simple
                job_def["script"].append(step.run)
            elif step.name:
                job_def["script"].append(f"echo 'Running step: {step.name}'")
                
        out[job.id] = job_def
        
    if stages:
        # Prepend stages to the top
        out = {"stages": stages, **out}
        
    return yaml.dump(out, sort_keys=False, default_flow_style=False)
