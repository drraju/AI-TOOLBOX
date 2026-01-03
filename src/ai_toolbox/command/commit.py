import click
import subprocess
from typing import List


@click.command()
def commit():
    """Generate a commit message based on staged changes.

    This command inspects staged git changes and returns a concise,
    one-line commit message summarizing the staged additions,
    modifications, and deletions.
    """
    try:
        proc = subprocess.run(
            ["git", "diff", "--staged", "--name-status"],
            capture_output=True,
            text=True,
            check=True,
        )
        output = proc.stdout.strip()

        if not output:
            click.echo("No staged changes found.")
            return

        lines: List[str] = [l for l in output.splitlines() if l.strip()]
        added: List[str] = []
        modified: List[str] = []
        deleted: List[str] = []

        for line in lines:
            parts = line.split("\t", 1)
            status = parts[0]
            path = parts[1] if len(parts) > 1 else ""
            if status == "A":
                added.append(path)
            elif status == "M":
                modified.append(path)
            elif status == "D":
                deleted.append(path)
            else:
                # treat unknown statuses as modified
                modified.append(path)

        segments: List[str] = []
        if added:
            segments.append(f"Add {len(added)} file(s)")
        if modified:
            segments.append(f"Modify {len(modified)} file(s)")
        if deleted:
            segments.append(f"Delete {len(deleted)} file(s)")

        summary = ", ".join(segments)
        # include up to three file names for context
        details: List[str] = (added + modified + deleted)[:3]
        details_str = ", ".join(details)

        message = summary if summary else "Update staged changes"
        if details_str:
            message = f"{message}: {details_str}"

        click.echo(message)

    except subprocess.CalledProcessError as e:
        click.echo(f"Error running git: {e}")
    except Exception as e:
        click.echo(f"Unexpected error: {e}")
