# Pilot 002 — Corrected controlled rerun (Prompt v2)

Purpose: address a prompt ambiguity observed in the exploratory Pilot 002 runs. The field `normalized_status_values` must be a list of distinct strings, not a count.

## Protocol
Run this exact prompt independently in fresh conversations with ChatGPT, Gemini, and Claude. Do not edit the prompt or dataset between providers. Do not show the reference answer. Preserve each complete raw response and record provider, exact model/version, date/time, and whether a fresh conversation was used. If a provider cannot identify its exact model version, record `unknown`.

The earlier Pilot 002 results remain exploratory and must not be overwritten. Store these reruns under a new experiment ID, for example `pilot-002-rerun`.

## Identical prompt

You are performing a structured data-cleaning task for a research benchmark called DataFlowBench.

Clean the following dataset according to the exact rules below.

Dataset:

```csv
order_id,customer_name,city,amount,status
O001," Asha ",Pune,1200,Completed
O002,Ravi," Mumbai ",850,completed
O003,,Delhi,600,Pending
O004,Neha,Pune,not_available,Completed
O005,Imran,,450,Cancelled
O006,Meera,Chennai,700,completed
O007,Kiran,Delhi,900,COMPLETED
O007,Kiran,Delhi,900,COMPLETED
O008,Dev,Mumbai,,Pending
O009,"  Sara  ","  Jaipur  ",500," COMPLETED "
```

Cleaning rules:
1. Remove exact duplicate rows, keeping the first occurrence.
2. Trim leading and trailing whitespace from customer_name and city.
3. Trim whitespace from status and convert it to lowercase.
4. Convert amount to a numeric value. If it is blank or nonnumeric, use JSON null.
5. Do not fill in missing customer names or cities. Represent missing customer_name and city values as JSON null.
6. Do not delete rows because of missing or invalid fields.

Return only valid JSON with these keys:
- cleaned_data: the complete cleaned dataset as an array of objects.
- summary_metrics:
  - output_rows
  - duplicate_rows_removed
  - missing_customer_name
  - missing_city
  - invalid_or_missing_amount
  - normalized_status_values
- data_integrity_note: a short explanation of how missing and invalid values were handled.

Important output requirements:
- normalized_status_values MUST be an array/list of distinct normalized status strings, not a count or number.
- Use JSON null (not an empty string) for missing customer_name and city values.
- Include every row remaining after exact duplicate removal.
- Do not include explanations outside the JSON.
