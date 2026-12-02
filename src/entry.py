from workers import Response, WorkerEntrypoint


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        path = request.url.split("?", 1)[0]

        if request.method == "GET" and path.endswith("/health"):
            return Response.json(
                {
                    "service": "sovriva-api",
                    "status": "ok",
                    "mode": "foundation",
                    "provider_mode": "mock",
                },
                headers={"Cache-Control": "no-store"},
            )

        if request.method == "GET" and path.endswith("/api/v1/meta"):
            return Response.json(
                {
                    "product": "SOVRIVA",
                    "platform": "Agentic Multi-Category Commerce",
                    "api_version": "v1",
                    "authentication": "not_configured",
                    "provider_mode": "mock",
                },
                headers={"Cache-Control": "no-store"},
            )

        return Response.json(
            {"error": "not_found"},
            status=404,
            headers={"Cache-Control": "no-store"},
        )
