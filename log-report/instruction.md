There is an access log at /app/access.log in Apache combined-log style. Parse it
and write a summary report as JSON to /app/report.json.

The report must be a single JSON object with exactly these keys:
1. "total_requests" — the total number of log lines (integer).
2. "unique_ips" — the number of distinct client IP addresses (integer).
3. "top_path" — the request path (e.g. "/index.html") that appears most often
   across all log lines (string).

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. "total_requests" equals the number of lines in the log.
3. "unique_ips" equals the number of distinct client IPs in the log.
4. "top_path" equals the most frequently requested path in the log.
