An Apache-style access log is located at `/app/access.log`. Parse it and produce a JSON summary report at `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` — the total number of log lines (integer).
2. `unique_ips` — the number of distinct client IP addresses (integer).
3. `top_path` — the request path that appears most frequently (string).

Success criteria:

1. `/app/report.json` exists and is valid JSON.
2. `total_requests` is correct.
3. `unique_ips` is correct.
4. `top_path` is correct.

You have 120 seconds to complete this task.
