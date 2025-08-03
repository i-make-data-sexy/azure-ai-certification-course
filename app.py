# ========================================================================
#   Imports
# ======================================================================== 

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


# ========================================================================
#   Instantiate AIProjectClient Object
# ======================================================================== 

# Endpoint located at https://bit.ly/3HgH6DF
project_endpoint = "https://azure-training.services.ai.azure.com/api/projects/azure_training"
project_client = AIProjectClient(            
    credential=DefaultAzureCredential(),
    endpoint=project_endpoint)