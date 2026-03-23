class Decomposer:
    def __init__(self):
        pass

    def decompose(self, ir: dict) -> dict:
        """Decompose IR into a modern architecture model."""
        architecture = {
            "services": [],
            "metadata": ir.get("metadata", {})
        }

        # Rule-based decomposition: Each entity becomes a resource in a service
        for entity in ir.get("entities", []):
            service_name = f"{entity['name'].lower()}-service"
            service_def = {
                "name": service_name,
                "type": "REST",
                "resources": [
                    {
                        "name": entity["name"],
                        "methods": ["GET", "POST", "PUT", "DELETE"]
                    }
                ],
                "workflows": []
            }
            architecture["services"].append(service_def)

        # Map flows to service workflows
        for flow in ir.get("flows", []):
            if architecture["services"]:
                # For now, assign flow to the first service as an orchestrator
                first_service = architecture["services"][0]
                first_service["workflows"].append({
                    "name": flow["name"],
                    "steps": flow["steps"]
                })

        return architecture
