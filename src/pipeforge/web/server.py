from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from ..models import Pipeline, Job, Step
from ..generators.github_actions import generate_github_actions
from ..generators.gitlab_ci import generate_gitlab_ci
from ..parsers.github_actions import parse_github_actions

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_yaml():
    data = request.json
    platform = data.get('platform', 'github')
    pipeline_dict = data.get('pipeline', {})
    
    # Reconstruct Pipeline object
    pipeline = Pipeline(
        name=pipeline_dict.get('name', 'My Pipeline'),
        on_events=pipeline_dict.get('on', ['push'])
    )
    
    for job_data in pipeline_dict.get('jobs', []):
        job = Job(
            id=job_data.get('id', 'job'),
            name=job_data.get('name', 'Job'),
            runs_on=job_data.get('runs_on', 'ubuntu-latest'),
            needs=job_data.get('needs', [])
        )
        for step_data in job_data.get('steps', []):
            job.steps.append(Step(
                name=step_data.get('name', ''),
                run=step_data.get('run', ''),
                uses=step_data.get('uses', '')
            ))
        pipeline.jobs.append(job)
        
    try:
        if platform == 'github':
            yaml_str = generate_github_actions(pipeline)
        elif platform == 'gitlab':
            yaml_str = generate_gitlab_ci(pipeline)
        else:
            return jsonify({"error": "Unsupported platform"}), 400
            
        return jsonify({"yaml": yaml_str})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
