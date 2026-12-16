# script version of the tiled-info notebook.

import os
from itertools import islice
from tiled.client import from_uri
import httpx2 as httpx

class WorkflowsAuth(httpx.Auth):
    """No-op auth: the platform attaches the authenticated user's
    credentials to requests sent through TILED_URL, so don't attempt
    a separate login flow."""

    def auth_flow(self, request): yield request

client = from_uri(os.environ["TILED_URL"], auth=WorkflowsAuth())#

print(f"Connected to Tiled catalog: {client}")

print(f"Top-level nodes are: {list(islice(client, 10))}")


p51_client = client["p51"]

print(f"p51 client: {list(islice(p51_client, 10))}")

print(dir(p51_client))

print(p51_client.__dict__.keys())