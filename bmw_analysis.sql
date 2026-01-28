
SELECT 
	model,
	sum(PROFIT2) as total_profit
	from bmw_sales
	GROUP by model
	ORDER BY total_profit DESC;


SELECT 
    transmission,
    SUM(PROFIT2) AS total_profit
FROM bmw
GROUP BY transmission
ORDER BY total_profit DESC;
