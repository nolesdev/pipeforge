from pipeforge.validators.schema_validator import validate_yaml

def test_validate_valid_yaml():
    yaml_content = """
name: valid
jobs:
  build:
    runs-on: ubuntu-latest
"""
    is_valid, msg = validate_yaml(yaml_content, 'github')
    assert is_valid == True

def test_validate_invalid_github():
    yaml_content = """
name: invalid
"""
    is_valid, msg = validate_yaml(yaml_content, 'github')
    assert is_valid == False
