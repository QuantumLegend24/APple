import pandas as pd
import matplotlib.pyplot as mp
import numpy as np
import plotly
import plotly.express as px

data=pd.read_csv("/Users/Tanishq/Desktop/Datascience/lesson14/apple.csv")

top_10=pd.DataFrame(data.groupby("Product")["ReleaseYear"].mean().nlargest(10).sort_values(ascending=False))

fig1=px.scatter(top_10,x=top_10.index,y="ReleaseYear",size="ReleaseYear",size_max=230,color=top_10.index,title="Top 10 products by the release year")
fig1.write_html("fig1.html",auto_open=True)

top_10a=pd.DataFrame(data.groupby("Product")["LaunchPriceUSD"].mean().nlargest(10).sort_values(ascending=False))

fig2=px.scatter(top_10a,x=top_10a.index,y="LaunchPriceUSD",size="LaunchPriceUSD",size_max=230,color=top_10a.index,title="Top 10 products by the price")
fig2.write_html("fig2.html",auto_open=True)

top_10b=pd.DataFrame(data.groupby("Product")["UnitsSold"].mean().nlargest(10).sort_values(ascending=False))

fig3=px.scatter(top_10b,x=top_10b.index,y="UnitsSold",size="UnitsSold",size_max=230,color=top_10b.index,title="Top 10 products by sold units")
fig3.write_html("fig3.html",auto_open=True)

top_10c=pd.DataFrame(data.groupby("Product")["ScreenSizeInch"].mean().nlargest(10).sort_values(ascending=False))

fig4=px.scatter(top_10c,x=top_10c.index,y="ScreenSizeInch",size="ScreenSizeInch",size_max=230,color=top_10c.index,title="Top 10 products by screen size")
fig4.write_html("fig4.html",auto_open=True)

top_10d=pd.DataFrame(data.groupby("Product")["BatteryMah"].mean().nlargest(10).sort_values(ascending=False))

fig5=px.scatter(top_10d,x=top_10d.index,y="BatteryMah",size="BatteryMah",size_max=230,color=top_10d.index,title="Top 10 products by battery capacity")
fig5.write_html("fig5.html",auto_open=True)

top_10e=pd.DataFrame(data.groupby("Product")["StorageGB"].mean().nlargest(10).sort_values(ascending=False))

fig6=px.scatter(top_10e,x=top_10e.index,y="StorageGB",size="StorageGB",size_max=230,color=top_10e.index,title="Top 10 products by storage")
fig6.write_html("fig6.html",auto_open=True)

top_10f=pd.DataFrame(data.groupby("Product")["WeightGrams"].mean().nlargest(10).sort_values(ascending=False))

fig7=px.scatter(top_10f,x=top_10f.index,y="WeightGrams",size="WeightGrams",size_max=230,color=top_10f.index,title="Top 10 products by weight")
fig7.write_html("fig7.html",auto_open=True)