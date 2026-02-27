class ArchitectureGenerator:
    def __init__(self, analysis_data):
        self.api_data = analysis_data.get('api', {})

    def generate(self):
        content = """# Architecture Diagram

This diagram shows the module structure and class relationships.

```mermaid
classDiagram
"""

        for module, data in self.api_data.items():
            for cls in data.get('classes', []):
                content += f"    class {cls['name']} {{\n"

                # Add methods
                for method in cls.get('methods', []):
                    content += f"        +{method}()\n"

                content += "    }\n"
                # Note: This simple version doesn't detect inheritance yet

        content += "```\n"
        return content
