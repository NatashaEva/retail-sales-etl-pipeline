-- Total pendapatan per kategori produk
SELECT
    "Product Category",
    SUM("Total Amount") AS revenue
FROM sales
GROUP BY "Product Category"
ORDER BY revenue DESC;

-- Total pendapatan per bulan
SELECT
    "Month_Name",
    SUM("Total Amount") AS revenue
FROM sales
GROUP BY "Month_Name"
ORDER BY revenue DESC;

-- Rata-rata transaksi per gender
SELECT
    "Gender",
    AVG("Total Amount") AS avg_transaction
FROM sales
GROUP BY "Gender";