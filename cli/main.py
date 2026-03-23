from layers.semantic.parser import CobolParser
from layers.reconstruction.extractor import BusinessLogicExtractor
from layers.transformation.decomposer import Decomposer
from layers.generation.openapi_gen import OpenAPIGenerator
from layers.generation.code_gen import CodeGenerator
from layers.migration.mapper import DataMapper
from orchestration.workflow import Orchestrator
from shared.ontology.manager import OntologyManager
from shared.audit.logger import AuditLogger
from agents.swarm import AgentSwarm
from shared.graph_store import GraphStore
import click
import sys
import os

@click.group()
def cli():
    """AI Legacy Code Transformation Engine CLI."""
    pass

@cli.command()
@click.argument('source_path', type=click.Path(exists=True))
@click.option('--domain', default='banking', help='Industry domain (banking, insurance)')
def analyze(source_path, domain):
    """Analyze legacy source code with industry ontology enrichment."""
    click.echo(f"Analyzing source: {source_path} using {domain} ontology.")
    
    audit = AuditLogger()
    audit.log("Analysis", "Started", {"source": source_path, "domain": domain})
    
    # 1. Parsing
    parser = CobolParser()
    with open(source_path, 'r') as f:
        structure = parser.parse(f.read())
    
    # 2. IR Extraction with Ontology
    extractor = BusinessLogicExtractor()
    ontology = OntologyManager()
    ir = extractor.extract(structure)
    enriched_ir = ontology.enrich_ir(ir, domain)
    
    click.echo(f"Enriched IR created. Domain Context: {enriched_ir.get('domain_context', 'N/A')}")
    for entity in enriched_ir.get("entities", []):
        if "ontology_match" in entity:
            click.echo(f" - Matched term: {entity['ontology_match']}")

    click.echo("\n--- Enriched IR ---")
    click.echo(extractor.to_json(enriched_ir))
    
    audit.log("Analysis", "Completed", {"entities": len(enriched_ir['entities'])})
    click.echo("\nAnalysis complete with audit trace.")

@cli.command()
@click.argument('source_path', type=click.Path(exists=True))
@click.option('--stack', default='FastAPI', help='Target stack (FastAPI, SpringBoot)')
def transform(source_path, stack):
    """Transform legacy code and log transformation trail."""
    click.echo(f"Transforming source: {source_path} to {stack}")
    audit = AuditLogger()
    audit.log("Transformation", "Started", {"source": source_path, "stack": stack})
    
    parser = CobolParser()
    extractor = BusinessLogicExtractor()
    with open(source_path, 'r') as f:
        structure = parser.parse(f.read())
    ir = extractor.extract(structure)
    
    decomposer = Decomposer()
    architecture = decomposer.decompose(ir)
    
    openapi = OpenAPIGenerator()
    code_gen = CodeGenerator(target_stack=stack)
    
    for service in architecture["services"]:
        click.echo(f"\n--- Service: {service['name']} ---")
        spec = openapi.generate(service)
        with open(f"{service['name']}_openapi.yaml", 'w') as f:
            f.write(spec)
        code = code_gen.generate(service)
        with open(f"{service['name']}_main.py", 'w') as f:
            f.write(code)
        click.echo(f"Generated artifacts for {service['name']}")

    audit.log("Transformation", "Completed", {"services": len(architecture['services'])})
    click.echo("\nTransformation complete.")

@cli.command()
@click.argument('source_path', type=click.Path(exists=True))
def migrate(source_path):
    """Generate data migration scripts from legacy structure."""
    click.echo(f"Generating migration for: {source_path}")
    parser = CobolParser()
    with open(source_path, 'r') as f:
        structure = parser.parse(f.read())
    
    mapper = DataMapper()
    mappings = mapper.map_schema(structure)
    script = mapper.generate_migration_script(mappings)
    
    output_file = "migration_script.py"
    with open(output_file, 'w') as f:
        f.write(script)
    click.echo(f"Migration script generated: {output_file}")

@cli.command()
@click.argument('source_path', type=click.Path(exists=True))
@click.pass_context
def orchestrate(ctx, source_path):
    """Run full pipeline with agent swarm oversight and real-world results."""
    click.echo("Initiating Orchestrated Pipeline...")
    audit = AuditLogger()
    audit.log("Pipeline", "Initiated", {"source": source_path})
    
    # 1. Run Analysis & Transform via existing logic
    # We'll call the actual functions to ensure artifacts are created
    click.echo("\n[Step 1/3] Running Architectural Analysis...")
    ctx.invoke(analyze, source_path=source_path, domain='banking')
    
    click.echo("\n[Step 2/3] Executing Microservice Transformation...")
    ctx.invoke(transform, source_path=source_path, stack='FastAPI')
    
    click.echo("\n[Step 3/3] Generating Data Migration Logic...")
    ctx.invoke(migrate, source_path=source_path)
    
    # Swarm Verification (simulation of human-in-the-loop)
    swarm = AgentSwarm()
    swarm_status = swarm.run_cycle(source_path)
    
    click.echo(f"\nSwarm Verification: {swarm_status['status']}")
    audit.log("Pipeline", "Finished", {"status": swarm_status['status']})

if __name__ == '__main__':
    cli()
