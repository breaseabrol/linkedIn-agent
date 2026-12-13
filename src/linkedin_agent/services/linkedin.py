import os

def publish_post(text: str) -> dict:
    if os.getenv("LINKEDIN_DRY_RUN", "true").strip().lower() != "false":
        print("[DRY RUN] Would post:\n", text)
        return {"id":"dry-run", "dry_run":True}

    raise NotImplementedError