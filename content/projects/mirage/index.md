---
title: "Mirage"
summary: "Service virtualization and traffic replay for performance testing, in one Go binary with a built-in web UI."
repo: "mirage"
weight: 10
image: "dashboard.png"
---

Mirage sits between your clients and an HTTP API. It can pass traffic through, record it, serve it back without the real API, inject faults, anonymize what it captured, and replay that traffic as a load test at a multiple of its original rate or error mix.

![The Mirage dashboard: requests per second, error rate, latency and in-flight requests across two services, with one replay running](dashboard.png)

## What it does

- **Record and virtualize.** Put a service in front of an API, record real traffic, then switch to virtualize. Requests are answered from the recording with the recorded latency, and the real API is never contacted. Hybrid mode answers from the recording and proxies what it has not seen.
- **Turn the dial.** Multiply the recorded error rate per endpoint, scale or fix the latency, or add fault rules: latency, errors, aborts, hangs and throttling.
- **Replay as a load test.** Timeline mode keeps the recorded shape and compresses it, so `--speed 10` is ten times the rate. Rate mode follows a constant rate or a staged ramp. Max mode is a closed loop. Latency is reported both as service time and corrected for coordinated omission.
- **Anonymize deterministically.** Detectors for emails, cards, SSNs and JWTs, plus JSONPath, header, query, cookie, form, regex and path rules. Hashes and fakes are keyed by a profile secret, so the same customer keeps the same fake identity in every request and response.
- **Run it in CI.** `mirage replay` is a headless load test with a summary table, a JSON result, and exit codes for error rate and p99 thresholds.

## Try it

```sh
make build                                    # bin/mirage (static, no cgo)
go run ./examples/demo-api -addr :7001 &      # a fake e-commerce API to play with
bin/mirage serve --config examples/mirage.yaml
go run ./examples/trafficgen -target http://127.0.0.1:9001 -rps 20 -duration 60s
```

Open `http://127.0.0.1:8484`. Then replay what you recorded ten times faster, with five times the errors:

```sh
bin/mirage replay --data mirage.db --recording demo-capture \
    --target http://127.0.0.1:9001 --speed 10 --error-amplification 5
```

![A replay in the Mirage web UI](replay.png)

The README on GitHub covers the service modes, request matching, the config file and every command.
