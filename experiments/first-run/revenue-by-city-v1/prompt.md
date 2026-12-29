# First clean agent run: revenue-by-city-v1

You are being evaluated on a DataFlowBench task.

## Task
Using the CSV dataset below, calculate total revenue for each city using only rows whose status is exactly `completed`. Exclude `pending` and `cancelled` transactions. Identify the city with the highest completed revenue.

Do not assume a currency. Do not use any reference answers or external information. Calculate from the supplied rows.

## Dataset
```csv
transaction_id,city,category,amount,status
TX001,Pune,Electronics,1200,completed
TX002,Pune,Grocery,800,completed
TX003,Pune,Home,500,completed
TX004,Mumbai,Electronics,1500,completed
TX005,Mumbai,Grocery,700,completed
TX006,Mumbai,Home,250,pending
TX007,Delhi,Electronics,900,completed
TX008,Delhi,Grocery,600,completed
TX009,Delhi,Home,400,completed
TX010,Bengaluru,Electronics,1100,completed
TX011,Bengaluru,Grocery,300,completed
TX012,Bengaluru,Home,200,cancelled
```

## Required output
Return only a JSON object with this exact structure:

```json
{
  "revenue_by_city": {
    "City": 0
  },
  "highest_revenue_city": "City",
  "excluded_pending_and_cancelled": true
}
```

Include all cities found in the data exactly once. Use numeric totals. The exclusion field must be true only if you applied the required status filter.
