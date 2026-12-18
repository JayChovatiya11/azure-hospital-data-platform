# Interview walkthrough
1. Why medallion: raw replay, validated silver, business gold.
2. Incremental: watermark + audit, only changed rows.
3. Quality: schema/null/duplicate/referential checks before silver.
4. SCD2: preserve history for department/patient changes.
5. Cost: partition by admission_date, AQE, right-size clusters.
