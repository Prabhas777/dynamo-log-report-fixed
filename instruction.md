There is an access log at `/app/access.log`. Parse the log and create a JSON summary report at the exact path `/app/report.json`.

Your report must be a JSON object with the following keys:
1. `/app/report.json` must be valid JSON containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must equal the number of non-empty request records.
3. `unique_ips` must equal the number of distinct client IP addresses.
4. `top_path` must equal the most frequently requested path.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.