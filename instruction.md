Read the Apache-style access log at /app/access.log and create a JSON report at /app/report.json. Treat every non-empty line as one request. The client IP is the first whitespace-separated field of each line. The requested path is the path between the HTTP method and protocol in the quoted request.

The report must satisfy these success criteria:

1. /app/report.json must contain valid JSON consisting of exactly three keys: "total_requests", "unique_ips", and "top_path". The first two values must be integers, and "top_path" must be a string.
2. "total_requests" must equal the number of non-empty lines in /app/access.log.
3. "unique_ips" must equal the number of distinct client IP addresses in /app/access.log.
4. "top_path" must equal the most frequently requested path in /app/access.log.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
