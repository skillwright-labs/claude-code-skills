---
name: websockets-realtime
description: Build realtime features (chat, live dashboards, notifications, collaborative editing, multiplayer presence) with WebSockets and alternatives, covering choosing a transport (WebSockets, Server-Sent Events, long polling, WebTransport) and managed services, server implementations (Node ws, Socket.IO, FastAPI/Starlette, Go, Phoenix Channels, Django Channels), message protocols and schemas, authentication on connect, rooms and pub/sub, horizontal scaling with Redis or a message broker and sticky sessions, reconnection with backoff and resuming missed messages, heartbeats and timeouts, backpressure and rate limiting, ordering and delivery guarantees, load balancer and proxy configuration (Nginx upgrade headers, idle timeouts), security (origin checks, input validation, cross-site WebSocket hijacking), and testing. Use when someone is adding realtime updates to an app, choosing between WebSockets and SSE, scaling a WebSocket server, or debugging dropped connections.
---

# WebSockets and Realtime

## 1. Context

Feature (one-way updates or two-way interaction), expected concurrent connections and message rates, latency needs, stack, hosting (serverless platforms often limit long-lived connections), mobile clients, and whether a managed service is acceptable.

## 2. Choosing a transport

- **Server-Sent Events (SSE)**: one-way server → client over HTTP; automatic reconnection and `Last-Event-ID` resume built into browsers' EventSource; great for notifications, feeds, dashboards, and streaming AI responses. Works through most proxies.
- **WebSockets**: full duplex, low overhead; chat, games, collaboration.
- **Long polling**: fallback for restrictive networks.
- **WebTransport**: newer, over HTTP/3 (supported in Chromium, Firefox and Safari 26.4+; Baseline since March 2026); consider for specialized low-latency needs.
- **Managed services** (Ably, Pusher, Supabase Realtime, Firebase, Liveblocks for collaboration) avoid running connection infrastructure; worth it for small teams.

## 3. Minimal server (Node, `ws`)

```js
import { WebSocketServer } from "ws";
import http from "node:http";

const server = http.createServer();
const wss = new WebSocketServer({ noServer: true });
const rooms = new Map(); // room -> Set<ws>

server.on("upgrade", async (req, socket, head) => {
  const origin = req.headers.origin;
  const user = await authenticate(req).catch(() => null);           // e.g. verify session cookie or short-lived token
  if (!user || !ALLOWED_ORIGINS.has(origin)) {
    socket.write("HTTP/1.1 401 Unauthorized\r\n\r\n");
    return socket.destroy();
  }
  wss.handleUpgrade(req, socket, head, (ws) => wss.emit("connection", ws, user));
});

wss.on("connection", (ws, user) => {
  ws.isAlive = true;
  ws.on("pong", () => (ws.isAlive = true));
  ws.on("message", (raw) => {
    let msg;
    try { msg = JSON.parse(raw); } catch { return ws.close(1007, "bad json"); }
    if (msg.type === "join" && typeof msg.room === "string" && canJoin(user, msg.room)) {
      if (!rooms.has(msg.room)) rooms.set(msg.room, new Set());
      rooms.get(msg.room).add(ws);
    } else if (msg.type === "say" && typeof msg.text === "string" && msg.text.length <= 2000 && rooms.get(msg.room)?.has(ws)) {
      for (const peer of rooms.get(msg.room) ?? []) {
        if (peer.readyState === peer.OPEN) peer.send(JSON.stringify({ type: "said", from: user.id, text: msg.text }));
      }
    }
  });
  ws.on("close", () => rooms.forEach((set) => set.delete(ws)));
});

setInterval(() => {                               // heartbeat: drop dead connections
  wss.clients.forEach((ws) => {
    if (!ws.isAlive) return ws.terminate();
    ws.isAlive = false;
    ws.ping();
  });
}, 30000);

server.listen(8080);
```

## 4. Client essentials

Reconnect with exponential backoff plus jitter (cap e.g. 30 s); re-authenticate and re-subscribe on reconnect; fetch missed state via a sequence number or timestamp ("give me events after N") or a REST snapshot; show connection status in the UI; queue outgoing messages while offline if appropriate.

## 5. Message design

Typed JSON envelopes `{type, id, ts, payload}` validated with a schema (zod, pydantic); include sequence numbers for ordering and dedupe; version the protocol; keep messages small (send diffs, not whole documents); binary formats (MessagePack, protobuf) for high-volume data.

## 6. Authentication and security

- Authenticate during the handshake: cookies (with **Origin header checks** to prevent cross-site WebSocket hijacking) or a short-lived token obtained from your API (avoid long-lived tokens in query strings, since URLs get logged).
- Authorize each action (joining rooms, sending to channels) on the server.
- Validate and size-limit every message; rate-limit per connection and per user; set a max payload size.
- Use `wss://` (TLS) only.

## 7. Scaling

One server holds connections in memory; with multiple instances, broadcast via **pub/sub** (Redis pub/sub or Streams, NATS, Kafka) so a message reaches clients connected to other instances (Socket.IO has a Redis adapter). Load balancers must support WebSocket upgrades; sticky sessions are needed for Socket.IO long-polling fallback. Track connections per instance; plan graceful shutdown (tell clients to reconnect elsewhere, drain). Presence (who's online) needs a shared store with TTLs.

## 8. Delivery guarantees

WebSockets deliver in order per connection but messages can be lost on disconnect. For important data, persist events first, use acknowledgments and sequence numbers, and let clients resume; make handlers idempotent. Don't treat the socket as the source of truth: the database is.

## 9. Proxies and infrastructure

Nginx:
```nginx
location /ws/ {
    proxy_pass http://app;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_read_timeout 3600s;
}
```
Idle timeouts on load balancers and proxies (often 60 s by default) close quiet connections: send heartbeats more often than the shortest timeout. Serverless platforms may need their specific WebSocket offerings (API Gateway WebSockets, Cloudflare Durable Objects).

## 10. Debugging and testing

Browser DevTools → Network → WS shows frames; check close codes (1006 abnormal closure usually means the network/proxy dropped it; 1008 policy violation; 1011 server error). Load test with k6 or Artillery (WebSocket scenarios); test reconnection by killing servers and toggling network; test with slow clients (backpressure: check `bufferedAmount` and drop or disconnect slow consumers).

## Output

A transport recommendation, server and client code for their stack, message schema, auth and security checks, scaling architecture with pub/sub, reconnection and resume logic, proxy configuration, and a testing plan.
