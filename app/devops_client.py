import requests
from requests.auth import HTTPBasicAuth
from urllib.parse import urlparse
import re


# ======================================================
# Extract Org, Project, Work Item ID
# ======================================================

def extract_details_from_url(url):
    """
    Extract organization, project, and work item ID
    from Azure DevOps browser URL.

    Supports:
    https://dev.azure.com/{org}/{project}/_workitems/edit/{id}
    """

    parsed = urlparse(url)

    if "dev.azure.com" not in parsed.netloc:
        raise Exception("Invalid Azure DevOps URL")

    path_parts = parsed.path.strip("/").split("/")

    # Expected structure:
    # {org}/{project}/_workitems/edit/{id}

    if len(path_parts) < 5:
        raise Exception(
            "Invalid Azure DevOps work item URL format.\n"
            "Expected: https://dev.azure.com/{org}/{project}/_workitems/edit/{id}"
        )

    organization = path_parts[0]   # frontline-data-solutions
    project = path_parts[1]        # EHS
    work_item_id = path_parts[-1]  # 41459

    if not work_item_id.isdigit():
        raise Exception("Invalid work item ID extracted from URL.")

    return organization, project, work_item_id


# ======================================================
# Clean HTML
# ======================================================

def clean_html(raw_html):
    if not raw_html:
        return ""

    clean = re.sub("<.*?>", "", raw_html)
    clean = clean.replace("&nbsp;", " ")
    clean = clean.replace("&amp;", "&")

    return clean.strip()


# ======================================================
# Fetch Work Item
# ======================================================

def fetch_work_item(url, pat_token):

    org, project, work_item_id = extract_details_from_url(url)

    print(f"DEBUG → ORG: {org} | PROJECT: {project} | ID: {work_item_id}")

    api_url = (
        f"https://dev.azure.com/{org}/{project}/_apis/wit/workitems/"
        f"{work_item_id}?$expand=relations&api-version=7.0"
    )

    response = requests.get(
        api_url,
        auth=HTTPBasicAuth("", pat_token),
        timeout=30
    )

    if response.status_code == 401:
        raise Exception("Unauthorized (401). Check PAT permissions.")

    if response.status_code == 403:
        raise Exception(
            f"Forbidden (403). You do not have access to project '{project}'."
        )

    if response.status_code == 404:
        raise Exception(
            f"Work item {work_item_id} not found in project '{project}'."
        )

    if not response.ok:
        raise Exception(
            f"Azure DevOps API Error\n"
            f"Status: {response.status_code}\n"
            f"Response: {response.text[:500]}"
        )

    data = response.json()
    fields = data.get("fields", {})

    title = fields.get("System.Title", "")
    description = clean_html(fields.get("System.Description", ""))
    acceptance_criteria = clean_html(
        fields.get("Microsoft.VSTS.Common.AcceptanceCriteria", "")
    )

    return f"""
Title: {title}

Description:
{description}

Acceptance Criteria:
{acceptance_criteria}
""".strip()
