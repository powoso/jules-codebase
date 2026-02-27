class OnboardingGenerator:
    def __init__(self, analysis_data):
        self.dependencies = analysis_data.get('dependencies', [])
        self.languages = analysis_data.get('languages', [])

    def generate(self):
        content = "# Onboarding Guide\n\n"

        content += "## Prerequisites\n"
        for lang in self.languages:
            if lang == 'Python':
                content += "- Python 3.x\n"
            elif lang == 'Node.js':
                content += "- Node.js & NPM\n"

        content += "\n## Installation\n"
        if 'Python' in self.languages:
            if any('requirements.txt' in d for d in self.dependencies): # Simplified check
                 content += "`pip install -r requirements.txt`\n"
            else:
                 content += "Install dependencies manually.\n"

        content += "\n## Running the Project\n"
        content += "*(Add specific run instructions here)*\n"

        return content
