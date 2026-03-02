# %%
import pandas as pd
import sqlalchemy

df = pd.read_csv("data/points_tmw.csv")
df

engine = sqlalchemy.create_engine("sqlite:///data/tmw.db")
df.to_sql("points", engine, if_exists="replace", index=False)
# %%

freq_produto= df.groupby(by="descProduto")[["idTransacao"]].count()

freq_produto["frea abs acum"] = freq_produto["idTransacao"].cumsum()

freq_produto["freq relativa"] = freq_produto["idTransacao"] / freq_produto["idTransacao"].sum()

freq_produto["freq rel acum"] = freq_produto["freq relativa"].cumsum()

freq_produto
# %%

freq_cat = df.groupby(by="descCategoriaProduto")[["idTransacao"]].count().rename(columns={"idTransacao": "Freq abs"})
freq_cat["freq abs acum"] = freq_cat["Freq abs"].cumsum()

freq_cat["freq rel"] = freq_cat["Freq abs"] / freq_cat["Freq abs"].sum()

freq_cat["freq rel acum"] = freq_cat["freq rel"].cumsum()
freq_cat

# %%
