"""
publish_datasource.py — publish a .hyper (or .tdsx) to Tableau Cloud with
tableauserverclient (TSC), then trigger an extract refresh.

Usage
-----
    python3 publish_datasource.py --server https://10ax.online.tableau.com \
        --site meridian-dev --project Dev --name "Meridian Web Sessions" \
        --file web_sessions.hyper [--mode Overwrite] [--refresh] [--dry-run]

Authentication uses a Personal Access Token (PAT). Create one in Tableau
Cloud under  My Account Settings -> Personal Access Tokens . Put the token
name and secret in environment variables, never in the script:
    TABLEAU_PAT_NAME   and   TABLEAU_PAT_SECRET

--dry-run prints every REST call the script would make and exits without
importing tableauserverclient or touching the network. Run it first.

Real run: pip install tableauserverclient
"""
import argparse
import os
import sys


def plan(args):
    """The sequence of calls, as text, for --dry-run and for the log."""
    pat = os.environ.get("TABLEAU_PAT_NAME", "<TABLEAU_PAT_NAME>")
    steps = [
        f"TSC.PersonalAccessTokenAuth(token_name={pat!r}, "
        f"personal_access_token='***', site_id={args.site!r})",
        f"TSC.Server({args.server!r}, use_server_version=True)",
        "server.auth.sign_in(auth)            # POST /api/<ver>/auth/signin",
        f"find project named {args.project!r}  # GET  /sites/<site>/projects",
        f"TSC.DatasourceItem(project_id=<id>, name={args.name!r})",
        f"server.datasources.publish(item, {args.file!r}, mode={args.mode!r})"
        "  # POST /sites/<site>/datasources?overwrite=true",
    ]
    if args.refresh:
        steps.append("server.datasources.refresh(item)  "
                     "# POST /sites/<site>/datasources/<id>/refresh")
    steps.append("server.auth.sign_out()               # POST /auth/signout")
    return steps


def run(args) -> int:
    import tableauserverclient as TSC  # imported here so --dry-run needs nothing

    name = os.environ.get("TABLEAU_PAT_NAME")
    secret = os.environ.get("TABLEAU_PAT_SECRET")
    if not name or not secret:
        print("set TABLEAU_PAT_NAME and TABLEAU_PAT_SECRET first", file=sys.stderr)
        return 2

    auth = TSC.PersonalAccessTokenAuth(name, secret, site_id=args.site)
    server = TSC.Server(args.server, use_server_version=True)
    with server.auth.sign_in(auth):            # signs out when the block ends
        req = TSC.RequestOptions()
        req.filter.add(TSC.Filter(TSC.RequestOptions.Field.Name,
                                  TSC.RequestOptions.Operator.Equals,
                                  args.project))
        projects, _ = server.projects.get(req)
        if not projects:
            print(f"project {args.project!r} not found", file=sys.stderr)
            return 3
        project = projects[0]

        item = TSC.DatasourceItem(project_id=project.id, name=args.name)
        mode = getattr(TSC.Server.PublishMode, args.mode)
        item = server.datasources.publish(item, args.file, mode)
        print(f"published {item.name} (id {item.id}) to {project.name}")

        if args.refresh:
            job = server.datasources.refresh(item)
            print(f"refresh job queued: {job.id}")
            # Optional: block until finished (raises on failure).
            # server.jobs.wait_for_job(job)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--server", required=True, help="e.g. https://10ax.online.tableau.com")
    ap.add_argument("--site", required=True, help="site content URL (the part after /site/)")
    ap.add_argument("--project", default="Dev")
    ap.add_argument("--name", required=True, help="published data source name")
    ap.add_argument("--file", required=True, help=".hyper or .tdsx to publish")
    ap.add_argument("--mode", default="Overwrite", choices=["CreateNew", "Overwrite", "Append"])
    ap.add_argument("--refresh", action="store_true", help="trigger an extract refresh after publishing")
    ap.add_argument("--dry-run", action="store_true", help="print the calls, make none")
    args = ap.parse_args(argv)

    print("plan:")
    for i, step in enumerate(plan(args), 1):
        print(f"  {i}. {step}")
    if args.dry_run:
        print("[dry-run] no calls made")
        return 0
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
