# Trawl

Setup and upgrade notes for the Unraid template of
[**Trawl**](https://github.com/germondai/trawl).

Trawl is a self-hosted web scraping engine and a **FlareSolverr / Byparr drop-in
replacement**. It bypasses JS challenges and captchas (Cloudflare, Turnstile,
Interstitial, reCAPTCHA v2, hCaptcha and GeeTest) and exposes a
FlareSolverr-compatible API, so it works out of the box with Prowlarr, Jackett,
Sonarr, Radarr and the rest of the *arr stack.

> Container image: `ghcr.io/germondai/trawl:latest` · Upstream project:
> <https://github.com/germondai/trawl> · Docs: <https://docs.trawltools.com>

## Install

1. In Unraid, open **Apps** (Community Applications).
2. Search for **Trawl** and click **Install**.
3. Leave the defaults and hit **Apply**. Trawl runs standalone; no extra
   containers are required.
4. Point your indexer at it. In Prowlarr or Jackett add a FlareSolverr proxy
   with the URL `http://<UNRAID-IP>:8191/`.

Most settings live in the template's **advanced view**. Every one of them can be
left at its default.

## Ports

| Port | Purpose | Required |
|------|---------|----------|
| `8191` | FlareSolverr-compatible API and the dashboard | Yes |
| `8192` | MITM forward proxy | Only if you enable MITM |

## Important: shared memory

The template sets **`--shm-size=1g`** in *Extra Parameters*. The browser pool
crashes on Docker's default 64 MB `/dev/shm`. **Do not remove this.**

## Older CPUs (no AVX2)

The standard image needs a CPU with AVX2 and a recent kernel. On older hardware
(for example Sandy Bridge or Ivy Bridge Xeons) change **Repository** to:

```text
ghcr.io/germondai/trawl:baseline
```

## Memory and browser pool

Each warm browser uses roughly **1 GB of RAM**. **Browser Pool Size** defaults
to `1`; raise it for more parallel solves. To use less memory on a mostly idle
server:

- **Cold Boot** `true` starts browsers on the first request instead of at startup.
- **Browser Idle Timeout (ms)**, for example `1800000`, closes browsers after 30
  idle minutes. They start again on the next request.
- **Max Content Processes** `1` trims each browser further.
- **DataDome Browsers** adds headful browsers (about 380 MB each) for sites
  protected by DataDome. Leave it at `0` unless you need them.

## Session cache and Redis

By default solved cookies and browser sessions are cached in memory
(**Session Cache** `memory`). To keep them across restarts, run a separate Redis
container and:

1. Set **Session Cache** to `redis`.
2. Set **Redis URL** to `redis://<REDIS-IP>:6379`.

Do not leave **Session Cache** empty: Trawl then expects Redis, and without a
Redis URL nothing is cached.

## Dashboard

Trawl serves a metrics dashboard at `http://<UNRAID-IP>:8191/dashboard`, which is
what the **WebUI** button opens. It is off by default.

1. Generate a token of at least 32 characters, for example with
   `openssl rand -hex 32`.
2. Set it as **Dashboard Token**. A token on its own enables the dashboard.
3. Open the WebUI and enter the token when the page asks for it.

Without a token, **Enable Dashboard** `true` serves the dashboard to anyone who
can reach port 8191. A token shorter than 32 characters stops the container.
History is stored under `/data/metrics` in the Appdata folder.

## Upstream proxies

**Proxy URL** is used from Tier 3 and **Residential Proxy URL** for the last-resort
Tier 4. Both accept `http://host:port`, `http://user:pass@host:port` or
`socks5://host:port`, and several URLs separated by commas form a pool.
**Proxy Selection** picks from a pool: `failover`, `roundrobin` or `random`.

## Optional: MITM forward proxy

Some clients only consume cookies and user-agent from `/v1` and then re-fetch
themselves, which fails on sites whose Cloudflare clearance is bound to the
browser's connection fingerprint. The MITM mode re-issues every request through
the browser pool.

1. Set **Enable MITM Proxy** to `true` (advanced view).
2. Install the proxy CA into the client's trust store. Fetch it from
   `http://<UNRAID-IP>:8191/proxy-ca.crt`. The CA persists under
   `/data/proxy-ca` in the Appdata folder.
3. Point the client's proxy setting at `http://<UNRAID-IP>:8192`.

**MITM Max Tier** caps escalation (for example `3` keeps it off residential
proxies) and **MITM Debug** logs every proxied request.

> **Security:** only expose the MITM proxy to trusted clients on a private
> interface. A client that trusts its CA can be impersonated to any host.

## Optional: CAPTCHA services

- **Speech to text.** reCAPTCHA audio challenges use Google's free endpoint by
  default. To stay local, set **STT URL** to a Whisper-compatible server, for
  example `http://<WHISPER-IP>:8080/inference`, plus **STT API Key** and
  **STT Model** if it needs them.
- **Vision model.** hCaptcha image challenges can be solved by an
  OpenAI-compatible endpoint with image input. Set **Vision URL** and
  **Vision Model** (both are required) and **Vision API Key** if needed.
  Challenge screenshots are sent to that endpoint.
- **2Captcha.** A paid fallback for reCAPTCHA v2 and Turnstile. Set
  **Paid CAPTCHA Solver** to `2captcha` and **2Captcha API Key**. Choosing
  `2captcha` without a key stops the container.

## Browser fingerprint

- **Browser Locale**: `auto` follows the country of the egress IP, or a tag
  such as `pt-BR` pins the language. Empty means `en-US`.
- **Browser OS**: `linux` pins the advertised operating system. Empty rotates
  profiles. `windows` and `macos` need fonts the published image omits.

Any other value in these two fields stops the container.

## Upgrading from the earlier template

Templates installed before Trawl v2 used settings that Trawl no longer reads.
After updating:

1. Edit the container and delete the old **MITM** variables whose keys start with
   `MITM_PROXY_` (`MITM_PROXY_ENABLED`, `MITM_PROXY_HOST`,
   `MITM_PROXY_MAX_TIER`, `MITM_PROXY_DEBUG`). Use **Enable MITM Proxy**
   instead.
2. Add **Session Cache** (`SESSION_CACHE_DRIVER`) with `memory` if it is
   missing. Without it Trawl expects Redis and caches nothing.
3. Consider lowering **Browser Pool Size**; the old default was `3`.

## Credits

Trawl is built and maintained by [germondai](https://github.com/germondai). This
repository only provides the Unraid template. License: MIT.
