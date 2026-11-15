# NYC 311 sample

`requests.csv`: every 311 service request created **Monday 2024-01-08 through Sunday 2024-01-14** (64,629 rows), 10 columns.

- Source: [NYC Open Data, 311 Service Requests from 2010 to Present](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/erm2-nwe9) (dataset `erm2-nwe9`)
- Downloaded 2026-11-06. Closed dates and statuses are as of that day, so a fresh download would give slightly different answers. Don't re-download unless you also rebuild the lesson and update its checks.
- Left exactly as the API returned it (no cleaning), so students see the real data.

To recreate:

```bash
curl -G "https://data.cityofnewyork.us/resource/erm2-nwe9.csv" \
  --data-urlencode "\$select=unique_key,created_date,closed_date,agency,complaint_type,descriptor,location_type,incident_zip,borough,status" \
  --data-urlencode "\$where=created_date between '2024-01-08T00:00:00' and '2024-01-14T23:59:59'" \
  --data-urlencode "\$order=unique_key" \
  --data-urlencode "\$limit=200000" \
  -o requests.csv
```
