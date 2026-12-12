---
name: grpc-protobuf
description: Design and build gRPC services with Protocol Buffers, covering when gRPC fits versus REST or GraphQL, writing .proto files (messages, services, field numbers, enums, oneof, well-known types like Timestamp and FieldMask), proto3 field presence and optional, backward and forward compatibility rules (never reuse field numbers, reserved), code generation with protoc and Buf (linting, breaking-change detection), unary and streaming RPCs, implementations in Go, Python, Java, Node and Rust, deadlines and cancellation, status codes and rich error details, metadata and authentication (TLS, mTLS, tokens), interceptors, retries and load balancing, health checks and reflection, browser clients with gRPC-Web and Connect, gRPC-Gateway/transcoding for REST, testing with grpcurl, and performance tuning. Use when someone is designing a gRPC API, writing proto files, debugging gRPC errors like DEADLINE_EXCEEDED or UNAVAILABLE, or evolving a schema without breaking clients.
---

# gRPC and Protocol Buffers

## 1. Context

Use case (internal microservices, mobile clients, browser, streaming), languages involved, existing APIs, deployment (Kubernetes, service mesh, load balancers), auth requirements, and performance needs.

**When gRPC fits**: internal service-to-service calls, polyglot systems needing strongly typed contracts, streaming, low latency and efficient payloads. **When REST/JSON may fit better**: public APIs for third parties, simple CRUD consumed by browsers, caching via HTTP semantics, teams without protobuf tooling. Browser support needs gRPC-Web or Connect.

## 2. Proto design

```proto
syntax = "proto3";
package orders.v1;
option go_package = "example.com/gen/orders/v1;ordersv1";

import "google/protobuf/timestamp.proto";
import "google/protobuf/field_mask.proto";

service OrderService {
  rpc GetOrder(GetOrderRequest) returns (Order);
  rpc ListOrders(ListOrdersRequest) returns (ListOrdersResponse);
  rpc UpdateOrder(UpdateOrderRequest) returns (Order);
  rpc WatchOrders(WatchOrdersRequest) returns (stream OrderEvent);
}

message Order {
  string id = 1;
  string customer_id = 2;
  OrderStatus status = 3;
  int64 total_cents = 4;
  string currency = 5;
  google.protobuf.Timestamp created_at = 6;
  optional string note = 7;          // explicit presence
}

enum OrderStatus {
  ORDER_STATUS_UNSPECIFIED = 0;      // zero value must be "unknown"
  ORDER_STATUS_PENDING = 1;
  ORDER_STATUS_PAID = 2;
}

message GetOrderRequest { string id = 1; }
message ListOrdersRequest { int32 page_size = 1; string page_token = 2; string filter = 3; }
message ListOrdersResponse { repeated Order orders = 1; string next_page_token = 2; }
message UpdateOrderRequest { Order order = 1; google.protobuf.FieldMask update_mask = 2; }
message WatchOrdersRequest { string customer_id = 1; }
message OrderEvent { Order order = 1; }
```
Conventions (Google AIP / Buf style): versioned packages (`v1`), a unique request message per RPC (never bare primitives; lets you add fields later); Buf's STANDARD lint also wants unique `XxxResponse` messages, while Google AIP-131 returns the resource directly as above (if you follow AIP, disable `RPC_RESPONSE_STANDARD_NAME` and `RPC_REQUEST_RESPONSE_UNIQUE` in `buf.yaml`), enum zero value `_UNSPECIFIED`, enum values prefixed with the enum name, `snake_case` fields, money as integer minor units or `google.type.Money`, pagination with tokens, `FieldMask` for partial updates.

## 3. Compatibility rules

- Never change a field's number or type; never reuse numbers: mark removed fields `reserved 4; reserved "old_name";`.
- Adding fields is safe (old clients ignore unknown fields); renaming is wire-safe but breaks JSON and generated code.
- proto3 scalars without `optional` can't distinguish "unset" from zero/empty: use `optional` or wrapper types where presence matters.
- Changing `repeated`, `oneof` membership or enum semantics can break clients.
- Use **Buf** (`buf lint`, `buf breaking --against '.git#branch=main'`) in CI to catch breaking changes. (Protobuf editions, starting with Edition 2023, are replacing proto2/proto3 syntax declarations; check your toolchain's support.)

## 4. Code generation

`buf generate` with `buf.gen.yaml` (or `protoc` with language plugins: `protoc-gen-go`, `protoc-gen-go-grpc`, `grpcio-tools` for Python, `@grpc/proto-loader` or `ts-proto`/Connect-ES for TypeScript, `tonic-build` for Rust). Commit generated code or generate in CI consistently; share protos via a schema repo or the Buf Schema Registry.

## 5. RPC types

Unary; server streaming (feeds, large results); client streaming (uploads); bidirectional (chat, realtime). Streams need flow control awareness, heartbeats for long-lived connections (keepalive settings), and reconnection logic.

## 6. Deadlines, cancellation, errors

- **Always set deadlines** on clients (e.g. `ctx, cancel := context.WithTimeout(ctx, 2*time.Second)`); propagate them to downstream calls; servers should check cancellation.
- Status codes: `INVALID_ARGUMENT`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `UNAVAILABLE` (retryable), `DEADLINE_EXCEEDED`, `INTERNAL`. Use rich error details (`google.rpc.Status` with `BadRequest`, `ErrorInfo`, `RetryInfo`).
- Retries: only for idempotent methods and retryable codes (`UNAVAILABLE`), via service config retry policy with backoff; beware retry storms.

## 7. Auth and security

TLS everywhere (mTLS for service-to-service, often via a service mesh); per-call credentials in metadata (`authorization: Bearer ...`); validate in server interceptors; authorize per method; limit message sizes (default max receive is 4 MB in many implementations); validate inputs (protovalidate).

## 8. Interceptors and operations

Interceptors/middleware for logging, metrics, tracing (OpenTelemetry), auth, and panic recovery. Health checking (`grpc.health.v1`), server reflection for tooling (disable or protect in production if needed), graceful shutdown.

## 9. Load balancing

gRPC uses long-lived HTTP/2 connections: L4 load balancers pin all requests to one backend. Use L7/HTTP/2-aware proxies (Envoy, service meshes, cloud L7 LBs) or client-side load balancing (DNS with `round_robin`, xDS). In Kubernetes, headless services + client-side LB or a mesh.

## 10. Browsers and REST

gRPC-Web (with an Envoy proxy) or **Connect** protocol (works over HTTP/1.1 and HTTP/2, supports JSON, browser-friendly; Connect servers also speak gRPC). For REST/JSON consumers: gRPC-Gateway or Envoy/Cloud transcoding with `google.api.http` annotations.

## 11. Testing and debugging

`grpcurl -plaintext localhost:50051 list` / `describe` / call methods with JSON; Postman and Kreya support gRPC; in-process test servers (bufconn in Go). Common errors: `UNAVAILABLE` (server down, TLS mismatch, wrong port, LB issue), `DEADLINE_EXCEEDED` (slow downstream, deadline too short, missing propagation), `UNIMPLEMENTED` (wrong package/service name or version mismatch), `RESOURCE_EXHAUSTED` (message size limits, rate limits).

## Output

A recommendation on gRPC vs. alternatives, proto definitions following conventions, compatibility and Buf CI setup, generation config, server and client code for their languages with deadlines, errors and interceptors, auth and load-balancing plan, browser/REST strategy, and a debugging checklist.
