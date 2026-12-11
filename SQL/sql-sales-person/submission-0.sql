-- Write your query below
select s.name
from sales_person s
left join orders o 
on s.sales_id = o.sales_id
left join company c 
on o.com_id = c.com_id and c.name ='CRIMSON'
GROUP BY s.sales_id
HAVING COUNT(c.com_id) = 0;
