# Architecture Diagram

This diagram shows the module structure and class relationships.

```mermaid
classDiagram
    class Scanner {
        +__init__()
        +scan()
    }
    class Analyzer {
        +__init__()
        +analyze()
        +_detect_language()
        +_parse_dependencies()
        +_extract_api()
    }
    class ApiGenerator {
        +__init__()
        +generate()
    }
    class ReadmeGenerator {
        +__init__()
        +generate()
        +_generate_tree()
    }
    class OnboardingGenerator {
        +__init__()
        +generate()
    }
    class ArchitectureGenerator {
        +__init__()
        +generate()
    }
```
