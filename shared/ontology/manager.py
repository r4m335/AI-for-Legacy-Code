from typing import Dict, Any, List

class OntologyManager:
    def __init__(self):
        self.ontologies = {
            "banking": {
                "terms": ["ACCOUNT", "BALANCE", "TRANSACTION", "INTEREST"],
                "entities": ["CustomerAccount", "LedgerEntry"],
                "workflows": ["FundTransfer", "InterestCalculation"]
            },
            "insurance": {
                "terms": ["POLICY", "CLAIM", "PREMIUM", "HOLDER"],
                "entities": ["InsurancePolicy", "ClaimRecord"],
                "workflows": ["ClaimProcessing", "PremiumCollection"]
            }
        }

    def enrich_ir(self, ir: dict, domain: str) -> dict:
        """Enrich IR with domain-specific ontology labels."""
        ontology = self.ontologies.get(domain.lower())
        if not ontology:
            return ir

        enriched_ir = ir.copy()
        enriched_ir["domain_context"] = domain.upper()
        
        # Simple enrichment logic: match terms in entities/flows
        entities = enriched_ir.get("entities", [])
        for entity in entities:
            name = str(entity.get("name", "")).upper()
            for term in ontology["terms"]:
                if term in name:
                    entity["ontology_match"] = term
                    entity["domain_type"] = "IndustryConcept"

        return enriched_ir
