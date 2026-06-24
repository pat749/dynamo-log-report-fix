# Access Log Report

Parse the access log at `/app/access.log` and produce a JSON summary.

The log file contains HTTP requests in standard Apache combined format. Each line has the client IP address at the start, followed by the request details.

Write your output to `/app/report.json` with this structure:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}
```

## Success Criteria

1. The file `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the total number of log entries.
3. `unique_ips` equals the count of distinct client IP addresses.
4. `top_path` is the request path that appears most frequently.
