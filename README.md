# Secure Incident Assistant Lab

A beginner-friendly Python project for looking up fictional incident reports. The application checks access before returning a record and includes only the fields approved for display.

## Run the demo

Requires Python 3.10 or newer, with no extra packages. In Windows PowerShell, replace `python3` with `py` if needed.

```sh
python3 incident_lookup.py viewer INC-001
python3 incident_lookup.py viewer INC-002
python3 -m unittest -v
```

The first lookup returns the camera incident. The second prints `Record unavailable.` and exits with status 1. The unit tests cover role-based access, field filtering, and whether changing a returned result can alter the source.

## Threat model

**Flow:** user → permission check → approved report fields → display.

- **Unauthorized access:** The lookup denies unknown roles and records outside the active role’s permissions. Missing and denied records have the same public response.
- **Sensitive data disclosure:** The lookup explicitly selects public fields instead of returning the full record.
- **Accidental record changes:** The lookup has no write path and returns a fresh dictionary.
- **Future AI summaries:** If a model is added, it should see only approved fields. A human should verify summaries against the original report and flag unsupported claims. The camera report records that the camera went offline; the cause is unknown.

**Scope:** All data is fictional. The role argument simulates identity; it does not authenticate anyone. This demo is local only and does not yet include an AI model, MCP server, database, or production authentication. Before exposing a service, use a verified identity supplied by the application rather than trusting the caller to choose a role.
