from pipeforge.models import Pipeline, Job, Step
from pipeforge.generators.github_actions import generate_github_actions

def test_github_actions_generator():
    p = Pipeline(name="Test")
    j = Job(id="build", name="Build")
    j.steps.append(Step(name="Checkout", uses="actions/checkout@v3"))
    p.jobs.append(j)
    
    yml = generate_github_actions(p)
    assert "name: Test" in yml
    assert "runs-on: ubuntu-latest" in yml
    assert "uses: actions/checkout@v3" in yml
