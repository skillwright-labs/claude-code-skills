---
name: prometheus-grafana-monitoring
description: Set up and improve monitoring with Prometheus and Grafana, covering metric types (counter, gauge, histogram, summary), instrumenting applications, exporters (node_exporter, blackbox, database exporters), scrape configs and service discovery, labels and cardinality control, PromQL (rate, increase, sum by, histogram_quantile, offsets, aggregations), recording rules, alerting rules and Alertmanager routing, SLOs and burn-rate alerts, the RED and USE methods, Grafana dashboards, variables and panels, Kubernetes monitoring (kube-prometheus-stack), long-term storage options, and common mistakes. Use when someone is writing PromQL, designing dashboards or alerts, instrumenting a service, or debugging missing or wrong metrics.
---

# Prometheus and Grafana Monitoring

## 1. Context

What's monitored (services, hosts, Kubernetes, databases), current setup (Prometheus version, Grafana version, managed services like Grafana Cloud or Amazon Managed Prometheus), the question the metric should answer, existing metric names and labels (`/metrics` output), and the symptom (no data, wrong numbers, noisy alerts).

## 2. Metric types and naming

- **Counter**: only increases (resets on restart): requests, errors, bytes. Name with `_total` (`http_requests_total`). Always query with `rate()`/`increase()`.
- **Gauge**: goes up and down: memory, queue depth, temperature.
- **Histogram**: bucketed observations (`_bucket`, `_sum`, `_count`) for latency; aggregatable across instances; native histograms are available in recent versions (enable them in the scrape config, verify the setting for your version; queries drop `le`: `histogram_quantile(0.95, sum by (service) (rate(http_request_duration_seconds[5m])))`).
- **Summary**: client-side quantiles; not aggregatable across instances (prefer histograms).
Units in names (`_seconds`, `_bytes`), base units, snake_case.

## 3. Labels and cardinality

Each unique label combination is a separate time series. Never use unbounded values (user IDs, emails, full URLs with IDs, request IDs) as labels; normalize paths to route templates (`/users/:id`). Watch series counts (`prometheus_tsdb_head_series`) and drop or relabel noisy labels with `metric_relabel_configs`.

## 4. Instrumenting (RED method for services)

Rate (requests/s), Errors (failed requests/s), Duration (latency histogram). Use official client libraries or OpenTelemetry with a Prometheus exporter; for hosts and resources use the USE method (Utilization, Saturation, Errors) via node_exporter.

## 5. PromQL essentials

```promql
# Request rate per service (5m window)
sum by (service) (rate(http_requests_total[5m]))

# Error ratio
sum by (service) (rate(http_requests_total{status=~"5.."}[5m]))
/
sum by (service) (rate(http_requests_total[5m]))

# p95 latency from a histogram (keep "le" in the aggregation)
histogram_quantile(0.95, sum by (le, service) (rate(http_request_duration_seconds_bucket[5m])))

# Memory available percentage per node
100 * node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes

# Week-over-week comparison
sum(rate(http_requests_total[5m])) / sum(rate(http_requests_total[5m] offset 1w))
```
`rate` range should cover at least 4× the scrape interval; `rate` before `sum` (never sum counters then rate); `increase()` for totals over a window (extrapolated, may be non-integer); `absent()` to alert on missing metrics.

## 6. Recording and alerting rules

Recording rules precompute expensive queries (`level:metric:operations` naming). Alerts should be actionable and symptom-based (user-facing errors and latency) rather than cause-based noise:
```yaml
groups:
  - name: api
    rules:
      - alert: HighErrorRate
        expr: |
          sum by (service) (rate(http_requests_total{status=~"5.."}[5m]))
          / sum by (service) (rate(http_requests_total[5m])) > 0.05
        for: 10m
        labels: {severity: page}
        annotations:
          summary: "{{ $labels.service }} 5xx ratio above 5%"
          runbook_url: https://example.com/runbooks/high-error-rate
```
Alertmanager routes by labels, groups related alerts, inhibits lower-severity alerts during bigger incidents, and supports silences. SLO-based multi-window, multi-burn-rate alerts (SRE workbook: page on 1h/5m at 14.4× and 6h/30m at 6× burn; ticket on 1d/2h at 3× and 3d/6h at 1×) reduce noise compared with static thresholds.

Alertmanager routing example:
```yaml
route:
  receiver: slack-default
  group_by: [alertname, service]
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  routes:
    - matchers: ['severity="page"']
      receiver: pagerduty
receivers:
  - name: slack-default
    slack_configs:
      - api_url_file: /etc/alertmanager/slack_url
        channel: '#alerts'
  - name: pagerduty
    pagerduty_configs:
      - routing_key_file: /etc/alertmanager/pd_key
```

## 7. Grafana dashboards

Start with a top row of key indicators (RED), then breakdowns; use variables (`$service`, `$instance`) with `label_values()` queries, consistent units and thresholds, time series for trends, stat panels for current values, heatmaps for histogram distributions; link panels to logs/traces; keep dashboards as code (JSON in git, provisioning, or Grafana's Terraform provider).

## 8. Operations

Scrape configs with service discovery (Kubernetes, EC2, file SD), `up` metric for target health, retention and storage sizing, remote write to long-term storage (Thanos, Mimir, VictoriaMetrics, managed services), high availability with paired Prometheus servers, and the kube-prometheus-stack Helm chart for Kubernetes (ServiceMonitor/PodMonitor resources).

## 9. Common mistakes

Graphing raw counters, averaging percentiles across instances, high-cardinality labels, alerts without `for:` (flapping) or without runbooks, `rate` windows shorter than two scrapes (empty results), and dashboards no one uses.

## Output

PromQL queries with explanations, instrumentation code suggestions, recording and alerting rules with runbook annotations, Alertmanager routing, dashboard layouts with panel queries, and cardinality fixes.
