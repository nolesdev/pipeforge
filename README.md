# 🛠️ pipeforge
![Build Status](https://github.com/nolesdev/pipeforge/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

**pipeforge** is a Visual CI/CD Pipeline Builder. Setting up CI/CD pipelines can be complex and error-prone. YAML syntax is often confusing, and developers waste hours debugging incorrect indentations or misspelled keys.

pipeforge provides a web-based GUI to visually build your pipelines by connecting job nodes, configuring them via intuitive forms, and exporting valid YAML for GitHub Actions, GitLab CI, or Jenkins.

## ✨ Features
- **Visual Node-based Builder**: Drag and drop jobs on a canvas.
- **Multi-Platform Export**: Support for GitHub Actions, GitLab CI.
- **Pre-built Job Templates**: Easily add jobs for Testing, Building, Deploying, and more.
- **Live YAML Preview**: See the YAML code generate as you build.
- **Existing YAML Validation**: Validate your current pipelines.

## 🚀 Installation

```bash
pip install pipeforge
```

Or from source:
```bash
git clone https://github.com/nolesdev/pipeforge.git
cd pipeforge
pip install -e .
```

## 💻 Usage

### Start the Visual Builder
```bash
pipeforge ui --port 5000
```
Then open `http://localhost:5000` in your browser.

### Validate an existing pipeline
```bash
pipeforge validate .github/workflows/main.yml --platform github
```

### Convert formats (Coming soon)
```bash
pipeforge convert gitlab-ci.yml --from gitlab --to github
```

## 📸 Screenshots
*(Imagine beautiful screenshots of a dark-themed canvas with glowing pipeline nodes here)*
- **Pipeline Canvas**: Visual representation of the job flow.
- **Properties Panel**: Easy-to-use form for job configuration.

## 🤝 Contributing
Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests to us.

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
