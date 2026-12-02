from urllib.parse import urlsplit

from workers import Response, WorkerEntrypoint


EXPECTED_TABLES = {
    "workspaces",
    "workspace_members",
    "categories",
    "suppliers",
    "products",
    "supplier_offers",
    "approval_requests",
    "audit_events",
}


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        path = urlsplit(request.url).path

        if request.method == "GET" and path == "/health":
            try:
                result = await self.env.DB.prepare(
                    "SELECT name FROM sqlite_master "
                    "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' "
                    "AND name NOT LIKE '_cf_%'"
                ).all()
                actual_tables = {row["name"] for row in result.results}
                missing_tables = sorted(EXPECTED_TABLES - actual_tables)
                if missing_tables:
                    return Response.json(
                        {
                            "service": "zovrena-api",
                            "status": "degraded",
                            "database": "connected",
                            "missing_tables": missing_tables,
                            "provider_mode": "mock",
                        },
                        status=503,
                        headers={"Cache-Control": "no-store"},
                    )
                return Response.json(
                    {
                        "service": "zovrena-api",
                        "status": "ok",
                        "database": "connected",
                        "schema": "0001_commerce_core",
                        "provider_mode": "mock",
                    },
                    headers={"Cache-Control": "no-store"},
                )
            except Exception:
                return Response.json(
                    {
                        "service": "zovrena-api",
                        "status": "degraded",
                        "database": "unavailable",
                        "provider_mode": "mock",
                    },
                    status=503,
                    headers={"Cache-Control": "no-store"},
                )

        if request.method == "GET" and path == "/api/v1/meta":
            return Response.json(
                {
                    "product": "ZOVRENA",
                    "platform": "Agentic Multi-Category Commerce",
                    "api_version": "v1",
                    "authentication": "not_configured",
                    "database": "zovrena-production",
                    "provider_mode": "mock",
                },
                headers={"Cache-Control": "no-store"},
            )

        return Response.json(
            {"error": "not_found"},
            status=404,
            headers={"Cache-Control": "no-store"},
        )
