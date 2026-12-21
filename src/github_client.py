"""GitHub GraphQL v4, with independent repository and language cursors."""
import requests

import config as cfg

GRAPHQL_ENDPOINT = "https://api.github.com/graphql"
LANGUAGES = """
  pageInfo { hasNextPage endCursor }
  edges { size node { name } }
"""
GRAPHQL_QUERY = """
query ($username: String!, $cursor: String, $first: Boolean!) {
  user(login: $username) {
    contributionsCollection @include(if: $first) {
      """ + "\n".join(field for field, _ in cfg.AXES.values()) + """
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(first: 50, after: $cursor, ownerAffiliations: [OWNER], privacy: PUBLIC,
                 orderBy: {field: NAME, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name isFork isArchived stargazerCount
        languages(first: 100) { """ + LANGUAGES + """ }
      }
    }
  }
}
"""
MORE_LANGUAGES = """
query ($username: String!, $name: String!, $cursor: String!) {
  repository(owner: $username, name: $name) {
    languages(first: 100, after: $cursor) { """ + LANGUAGES + """ }
  }
}
"""


def query(session, document, **variables):
    response = session.post(GRAPHQL_ENDPOINT, json={"query": document, "variables": variables}, timeout=30)
    response.raise_for_status()
    result = response.json()
    if result.get("errors") or not result.get("data"):
        raise RuntimeError("GitHub GraphQL failed; check permissions, username and rate limit.")
    return result["data"]


def next_cursor(connection, previous):
    info = connection["pageInfo"]
    if not info["hasNextPage"]:
        return None
    if not info["endCursor"] or info["endCursor"] == previous:
        raise RuntimeError("GitHub returned an invalid pagination cursor")
    return info["endCursor"]


def fetch_github_data(username: str, token: str) -> dict:
    if not token:
        raise RuntimeError("Missing GitHub token. Set GH_PAT or GITHUB_TOKEN.")
    with requests.Session() as session:
        session.headers.update({"Authorization": f"Bearer {token}", "User-Agent": "MinatoHarbor-Generator"})
        cursor = None
        user = {}
        repos = []
        while True:
            page = query(session, GRAPHQL_QUERY, username=username, cursor=cursor, first=cursor is None)["user"]
            if not page:
                raise RuntimeError("GitHub returned no user data.")
            if cursor is None:
                user = page
            connection = page["repositories"]
            for repo in connection["nodes"]:
                languages = repo["languages"]
                after = next_cursor(languages, None)
                while after:
                    more = query(session, MORE_LANGUAGES, username=username,
                                 name=repo["name"], cursor=after)["repository"]["languages"]
                    languages["edges"].extend(more["edges"])
                    after = next_cursor(more, after)
                repos.append(repo)
            cursor = next_cursor(connection, cursor)
            if not cursor:
                user["repositories"]["nodes"] = repos
                return user
