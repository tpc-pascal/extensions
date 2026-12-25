const KAGGLE_API = "https://www.kaggle.com/api/v1";
const ALLOWED_ORIGINS = ["https://tpc-pascal.github.io"];
const OWNER_RE = /^[A-Za-z0-9_-]{1,50}$/;
const SLUG_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

function corsHeaders(origin) {
  return {
    "Access-Control-Allow-Origin": origin,
    "Access-Control-Expose-Headers": "X-Proxy-Upstream",
    "Vary": "Origin",
  };
}

function jsonResponse(body, status, headers) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      ...headers,
      "Content-Type": "application/json",
      "Cache-Control": "no-store",
    },
  });
}

export default {
  async fetch(request) {
    const origin = request.headers.get("Origin");
    if (!origin || !ALLOWED_ORIGINS.includes(origin)) {
      return new Response("Forbidden origin", { status: 403 });
    }

    const base = corsHeaders(origin);
    if (request.method === "OPTIONS") {
      return new Response(null, {
        status: 204,
        headers: {
          ...base,
          "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
          "Access-Control-Allow-Headers": "Authorization, Content-Type",
          "Access-Control-Max-Age": "600",
        },
      });
    }

    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "") || "/";
    const isStatus = path === "/status" && request.method === "GET";
    const isPush = path === "/push" && request.method === "POST";
    if (!isStatus && !isPush) {
      return new Response("Not found", { status: 404, headers: base });
    }

    const authorization = request.headers.get("Authorization");
    if (!authorization) {
      return jsonResponse({ error: "Missing Authorization header" }, 401, base);
    }

    let upstreamUrl;
    let init;
    if (isStatus) {
      const owner = url.searchParams.get("owner") || "";
      const slug = url.searchParams.get("slug") || "";
      if (!OWNER_RE.test(owner) || !SLUG_RE.test(slug)) {
        return jsonResponse({ error: "Invalid owner or kernel slug" }, 400, base);
      }
      upstreamUrl = `${KAGGLE_API}/kernels/status/${encodeURIComponent(owner)}/${encodeURIComponent(slug)}`;
      init = {
        method: "GET",
        headers: { Authorization: authorization, Accept: "application/json" },
      };
    } else {
      upstreamUrl = `${KAGGLE_API}/kernels/push`;
      init = {
        method: "POST",
        headers: {
          Authorization: authorization,
          "Content-Type": "application/json",
        },
        body: await request.text(),
      };
    }

    let upstream;
    try {
      upstream = await fetch(upstreamUrl, init);
    } catch {
      return jsonResponse({ error: "Could not reach the Kaggle API" }, 502, base);
    }

    return new Response(upstream.body, {
      status: upstream.status,
      headers: {
        ...base,
        "Content-Type": upstream.headers.get("Content-Type") || "application/json",
        "Cache-Control": "no-store",
        "X-Proxy-Upstream": "kaggle",
      },
    });
  },
};
