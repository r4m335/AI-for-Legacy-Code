import re
import os

class CobolParser:
    def __init__(self):
        # Regex patterns for COBOL structure
        self.patterns = {
            "division": re.compile(r"^\s*([A-Z0-9-]+)\s+DIVISION\.", re.MULTILINE | re.IGNORECASE),
            "section": re.compile(r"^\s*([A-Z0-9-]+)\s+SECTION\.", re.MULTILINE | re.IGNORECASE),
            "paragraph": re.compile(r"^\s*([A-Z0-9-]+)\.\s*$", re.MULTILINE | re.IGNORECASE),
            "display": re.compile(r"^\s*DISPLAY\s+(.*)\.", re.MULTILINE | re.IGNORECASE),
            "call": re.compile(r"^\s*CALL\s+['\"](.*)['\"]", re.MULTILINE | re.IGNORECASE),
        }

    def parse(self, source_code):
        if hasattr(source_code, 'read'):
            source_code = source_code.read()
            
        if isinstance(source_code, bytes):
            source_code = source_code.decode("utf8")

        structure = {
            "divisions": [],
            "calls": [],
            "metadata": {"type": "cobol_baseline"}
        }

        # Extract divisions
        for match in self.patterns["division"].finditer(source_code):
            structure["divisions"].append({
                "name": match.group(1).upper(),
                "offset": match.start()
            })

        # Extract calls (external dependencies)
        for match in self.patterns["call"].finditer(source_code):
            structure["calls"].append({
                "target": match.group(1),
                "offset": match.start()
            })

        return structure

    def get_ast_json(self, structure):
        """For compatibility with the planned API."""
        return structure
