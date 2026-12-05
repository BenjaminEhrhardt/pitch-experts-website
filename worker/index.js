// Pitch Experts – Worker vor der statischen Website.
// Alles unter /api/ wird hier beantwortet, alles andere kommt aus dem Ordner site/.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/health") {
      return Response.json({ ok: true, mail: Boolean(env.RESEND_API_KEY) }, { headers: { "Cache-Control": "no-store" } });
    }
    if (url.pathname.startsWith("/api/")) {
      return Response.json({ ok: false, error: "not_implemented" }, { status: 501 });
    }
    return env.ASSETS.fetch(request);
  },
};
