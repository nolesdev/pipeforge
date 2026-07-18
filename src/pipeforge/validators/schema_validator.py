import yaml

def validate_yaml(content: str, platform: str):
    """Basic validation logic for pipeline YAMLs."""
    try:
        data = yaml.safe_load(content)
        if not isinstance(data, dict):
            return False, "YAML must be a dictionary at the root level."
            
        if platform == 'github':
            if 'jobs' not in data:
                return False, "Missing 'jobs' key required by GitHub Actions."
        elif platform == 'gitlab':
            # GitLab CI might not have a specific root key required besides jobs being defined
            pass
            
        return True, "Valid syntax."
    except yaml.YAMLError as e:
        return False, f"YAML parsing error: {e}"
