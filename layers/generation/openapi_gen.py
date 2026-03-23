import yaml
from typing import Dict, Any

class OpenAPIGenerator:
    def __init__(self):
        pass

    def generate(self, service_definition: Dict[str, Any]) -> str:
        """Generate OpenAPI spec for a given service definition."""
        name = str(service_definition["name"])
        
        spec: Dict[str, Any] = {
            "openapi": "3.0.0",
            "info": {
                "title": f"{name.capitalize()} API",
                "version": "1.0.0",
                "description": f"Modernized API for {name}"
            },
            "paths": {},
            "components": {
                "schemas": {}
            }
        }

        paths: Dict[str, Any] = spec["paths"]

        for resource in service_definition.get("resources", []):
            path_name = f"/{str(resource['name']).lower()}"
            resource_paths: Dict[str, Any] = {}
            paths[path_name] = resource_paths
            
            for method in resource.get("methods", []):
                resource_paths[method.lower()] = {
                    "summary": f"{method.capitalize()} {resource['name']}",
                    "responses": {
                        "200": {
                            "description": "Successful operation"
                        }
                    }
                }

        return yaml.dump(spec, sort_keys=False)
