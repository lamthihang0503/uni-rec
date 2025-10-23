import yaml
import os
from pathlib import Path

PROJECT_PATH = Path(__file__).parent

with open(os.path.join(PROJECT_PATH, "config.yaml"), "r") as f:
    cfg = yaml.safe_load(f)
MODELS = cfg.get('models')

ONTOLYGY_PATH = PROJECT_PATH / "src" / "ontology" / "uni_onto.rdf"
DATA_PATH = PROJECT_PATH / "src" / "ontology" / "university-datafake-31-mapping-output.ttl"

