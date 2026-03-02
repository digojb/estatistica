with tb_freq_abs as (
    select descProduto, count(idTransacao) as freq_abs 
    from points 
    group by descProduto
),
tb_freq_abs_acum as(

    select *, sum(freq_abs) over (PARTITION BY 1 ORDER BY descProduto) as freq_abs_acum,
    1.0 * freq_abs / (select sum(freq_abs) from tb_freq_abs) as freq_rel
    from tb_freq_abs
)
select *, sum(freq_rel) over (PARTITION by 1 ORDER BY descProduto) as freq_rel_acum
from tb_freq_abs_acum



