const BASE_URL = "http://localhost:8080";

async function safeFetch(path, options = {}) {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const text = await res.text();
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    data = text;
  }
  return { status: res.status, data };
}

document.addEventListener("DOMContentLoaded", () => {
  const healthBtn = document.getElementById("ping-health");
  const healthOut = document.getElementById("health-output");

  const ingestBtn = document.getElementById("ingest-btn");
  const ingestOut = document.getElementById("ingest-output");

  const searchBtn = document.getElementById("search-btn");
  const searchOut = document.getElementById("search-output");

  healthBtn.onclick = async () => {
    healthOut.textContent = "Pinging /health ...";
    const res = await safeFetch("/health");
    healthOut.textContent = JSON.stringify(res, null, 2);
  };

  ingestBtn.onclick = async () => {
    const id = document.getElementById("ingest-id").value || "demo-" + Date.now();
    const title = document.getElementById("ingest-title").value || "Untitled";
    const description = document.getElementById("ingest-desc").value || "";
    const tagsRaw = document.getElementById("ingest-tags").value || "";
    const tags = tagsRaw
      .split(",")
      .map((t) => t.trim())
      .filter(Boolean);

    ingestOut.textContent = "Sending /ingest/item ...";
    const res = await safeFetch("/ingest/item", {
      method: "POST",
      body: JSON.stringify({
        id,
        title,
        description,
        tags,
        source: "interface://local-console",
      }),
    });
    ingestOut.textContent = JSON.stringify(res, null, 2);
  };

  searchBtn.onclick = async () => {
    const query =
      document.getElementById("search-query").value ||
      "umutlu distopik hikaye";
    searchOut.textContent = "Searching /search/semantic ...";
    const res = await safeFetch("/search/semantic", {
      method: "POST",
      body: JSON.stringify({ query, top_k: 5 }),
    });
    searchOut.textContent = JSON.stringify(res, null, 2);
  };
});


