class ApiGenerator:
    def __init__(self, analysis_data):
        self.api_data = analysis_data.get('api', {})

    def generate(self):
        content = "# API Documentation\n\n"

        for module, data in self.api_data.items():
            content += f"## Module: `{module}`\n\n"

            if data.get('classes'):
                content += "### Classes\n"
                for cls in data['classes']:
                    doc = cls['docstring'] if cls['docstring'] else "No docstring provided."
                    content += f"#### `class {cls['name']}`\n"
                    content += f"{doc}\n\n"
                    if cls['methods']:
                        content += "**Methods:**\n"
                        for method in cls['methods']:
                            content += f"- `{method}`\n"
                    content += "\n"

            if data.get('functions'):
                content += "### Functions\n"
                for func in data['functions']:
                    doc = func['docstring'] if func['docstring'] else "No docstring provided."
                    content += f"#### `def {func['name']}():`\n"
                    content += f"{doc}\n\n"

            if not data.get('classes') and not data.get('functions'):
                content += "*No classes or top-level functions found.*\n\n"

        return content
