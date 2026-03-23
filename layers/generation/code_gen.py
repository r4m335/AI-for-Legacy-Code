class CodeGenerator:
    def __init__(self, target_stack="FastAPI"):
        self.target_stack = target_stack

    def generate(self, service_definition):
        """Generate boilerplate code for a given service definition."""
        name = service_definition["name"]
        
        if self.target_stack == "FastAPI":
            return self._generate_fastapi(service_definition)
        else:
            return f"# Boilerplate for {name} ({self.target_stack}) - Not supported yet."

    def _generate_fastapi(self, service):
        code = [
            "from fastapi import FastAPI",
            f"app = FastAPI(title='{service['name'].capitalize()} API')",
            "",
            "@app.get('/')",
            "async def root():",
            "    return {'message': 'Welcome to the modernized service!'}",
            ""
        ]

        for resource in service["resources"]:
            path = resource["name"].lower()
            code.append(f"@app.get('/{path}')")
            code.append(f"async def get_{path}():")
            code.append(f"    return {{'resource': '{resource['name']}', 'status': 'transformed'}}")
            code.append("")

        return "\n".join(code)
