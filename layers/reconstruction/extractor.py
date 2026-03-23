import json

class BusinessLogicExtractor:
    def __init__(self):
        pass

    def extract(self, parser_output):
        """Convert parser output (AST/Structural) into Domain IR."""
        ir = {
            "entities": [],
            "flows": [],
            "metadata": parser_output.get("metadata", {})
        }

        # Simple heuristic for identifying entities (e.g., from DATA DIVISION)
        # In a real system, this would involve deeper AST analysis or LLMs.
        for div in parser_output.get("divisions", []):
            if div["name"] == "DATA":
                ir["entities"].append({
                    "name": "LegacyDataStructure",
                    "source": "DATA DIVISION"
                })
            
            if div["name"] == "PROCEDURE":
                ir["flows"].append({
                    "name": "MainExecutionFlow",
                    "steps": ["Initialization", "Processing", "Termination"]
                })

        return ir

    def to_json(self, ir):
        return json.dumps(ir, indent=2)
