# THIS CODE IS PARTLY BASED ON THE ONE CREATED FOR THE ROAD NETWORK ("ProjectDNS.ipynb") 
# AND ADAPTED TO THE PUBLIC TRANSPORT NETWORK OF THE RANDSTAD AREA IN THE NETHERLANDS.

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import networkx as nx
from pprint import pprint
import seaborn as sns
import random

pos = {
    "Den Helder": (4.760, 52.957), # Station
    "Schagen": (4.805, 52.786), # Station
    "Heerhugowaard": (4.823, 52.670),   # Station
    "Alkmaar": (4.740, 52.638), # Station
    "Hoorn": (5.055, 52.645),  # Station
    "Heemskerk": (4.687, 52.495),   # Station
    "Zaandam": (4.814, 52.439),    # Station
    "Medemblik": (5.028, 52.686), # Gemeente
    "Purmerend": (4.954, 52.504), # Station
    "Beverwijk": (4.656, 52.478), # Station
    "Amsterdam": (4.898, 52.380), # Station Centraal
    "Schiphol": (4.762, 52.309),   # Station
    "IJmuiden": (4.624, 52.461),  # Gemeente Velsen
    "Haarlem": (4.640, 52.388),   # Station
    "Amstelveen": (4.845, 52.301), # Gemeente
    "Woerden": (4.894, 52.085), # Station
    "Utrecht": (5.111, 52.088), # Station Centraal
    "Bussum": (5.157, 52.280), # Station Naarden-Bussum
    "Almere": (5.217, 52.375), # Station Centrum
    "Leiden": (4.482, 52.166), # Station Centraal
    "Rotterdam": (4.469, 51.925), # Station Centraal
    "Alphen aan den Rijn": (4.657, 52.124), # Station
    "Gouda": (4.706, 52.017),   # Station
    "Hilversum": (5.181, 52.227), # Station
    "Bilthoven": (5.204, 52.130), # Station
    "Zeist": (5.261, 52.065), # Station Driebergen-Zeist
    "Houten": (5.168, 52.034), # Station
    "Nieuwegein": (5.086, 52.027), # Gemeente
    "Gorinchem": (4.968, 51.834), # Station
    "Huizen": (5.243, 52.299), # Gemeente
    "Noordwijk": (4.449, 52.234), # Gemeente
    "Katwijk": (4.414, 52.199), # Gemeente
    "Den Haag": (4.325, 52.081), # Station Centraal
    "Pijnacker-Nootdorp": (4.437, 52.021), # Metro Station Pijnacker-Nootdorp Centrum
    "Schiedam": (4.410, 51.922), # Station Centrum
    "Spijkenisse": (4.334, 51.846), # Metro Station Spijkenisse Centrum
    "Middelharnis": (4.161, 51.755), # Gemeente
    "Oud-Beijerland": (4.406, 51.820), # Gemeente
    "Barendrecht": (4.553, 51.856), # Station
    "Krimpen aan den IJssel": (4.588, 51.914), # Gemeente
    "Capelle aan den IJssel": (4.584, 51.954), # Station Capelle Schollevaar
    "Zoetermeer": (4.477, 52.048), # Station
    "Berkel en Rodenrijs": (4.455, 51.990),   # Metro Station Berkel-Westpolder
    "Amersfoort": (5.372, 52.154), # Station Centraal
    "Soest": (5.310, 52.173), # Station
    "Veenendaal": (5.549, 52.020), # Station Centrum 
    "Leidschendam": (4.382, 52.078), # Metro Station Leidschendam-Voorburg
    "Dordrecht": (4.666, 51.807), # Station
    "Rijswijk": (4.320, 52.039), # Station
    "Delft": (4.358, 52.007), # Station
    "Naaldwijk": (4.219, 51.990), # Gemeente
    "Vlaardingen": (4.344, 51.903), # Metro Station Vlaardingen Centrum
    "Zwijndrecht": (4.641, 51.815), # Station
    "Ridderkerk": (4.600, 51.872), # Gemeente
}

edges = [
    # 1 - Den Helder
    ("Den Helder", "Schagen", {"time": 18, "type": "IC"}),

    ########################################

    # 2 - Schagen
    ("Schagen", "Heerhugowaard", {"time": 10, "type": "IC"}),

    ########################################

    # 3 - Heerhugowaard
    ("Heerhugowaard", "Alkmaar", {"time": 8, "type": "IC"}),
    ("Heerhugowaard", "Hoorn", {"time": 15, "type": "Sprinter"}),
    
    ########################################

    # 4.1 - Alkmaar
    ("Alkmaar", "Heemskerk", {"time": 20, "type": "Sprinter"}),
    ("Alkmaar", "Zaandam", {"time": 25, "type": "IC"}),

    # 4.2 - Hoorn
    ("Hoorn", "Medemblik", {"time": 23, "type": "Bus"}),
    ("Hoorn", "Purmerend", {"time": 14, "type": "Sprinter"}),

    ########################################

    # 5.1 - Heemskerk
    ("Heemskerk", "Beverwijk", {"time": 3, "type": "Sprinter"}),

    # 5.2 - Zaandam
    ("Zaandam", "Amsterdam", {"time": 12, "type": "Sprinter"}),
    ("Zaandam", "Schiphol", {"time": 21, "type": "Sprinter"}),
    ("Zaandam", "Purmerend", {"time": 14, "type": "Sprinter"}),
    
    # 5.3 - Medemblijk - No more connections
    
    # 5.4 - Purmerend - No more connections

    ########################################

    # 6.1 - Beverwijk
    ("Beverwijk", "IJmuiden", {"time": 16, "type": "Bus"}),
    ("Beverwijk", "Haarlem", {"time": 17, "type": "Sprinter"}),

    # 6.2 - Amsterdam
    ("Amsterdam", "Haarlem", {"time": 15, "type": "IC"}),
    ("Amsterdam", "Schiphol", {"time": 15, "type": "Sprinter"}),
    ("Amsterdam", "Amstelveen", {"time": 41, "type": "Bus"}), # Metro + Tram + Bus + Bus
    ("Amsterdam", "Woerden", {"time": 37, "type": "Sprinter"}),
    ("Amsterdam", "Utrecht", {"time": 27, "type": "IC"}),
    ("Amsterdam", "Bussum", {"time": 24, "type": "Sprinter"}),
    ("Amsterdam", "Almere", {"time": 20, "type": "IC"}),
    
    # 6.3 - Schiphol
    ("Schiphol", "Haarlem", {"time": 41, "type": "Bus"}),
    ("Schiphol", "Leiden", {"time": 16, "type": "IC"}),
    ("Schiphol", "Rotterdam", {"time": 27, "type": "IC"}), 
    ("Schiphol", "Alphen aan den Rijn", {"time": 36, "type": "Bus"}),
    ("Schiphol", "Woerden", {"time": 40, "type": "Sprinter"}),
    ("Schiphol", "Utrecht", {"time": 33, "type": "IC"}),
    ("Schiphol", "Amstelveen", {"time": 32, "type": "Bus"}),
    ("Schiphol", "Bussum", {"time": 36, "type": "Sprinter"}),
    ("Schiphol", "Almere", {"time": 31, "type": "IC"}),
    
    # 6.4 - Purmerend - No more connections

    ########################################

    # 7.1 - IJmuiden
    ("IJmuiden", "Haarlem", {"time": 32, "type": "Bus"}),

    # 7.2 - Haarlem
    ("Haarlem", "Leiden", {"time": 20, "type": "IC"}),

    # 7.3 - Amstelveen - No more connections

    # 7.4 - Woerden
    ("Woerden", "Alphen aan den Rijn", {"time": 16, "type": "Sprinter"}), # Sprinter
    ("Woerden", "Gouda", {"time": 12, "type": "Sprinter"}), # Sprinter
    ("Woerden", "Utrecht", {"time": 17, "type": "Sprinter"}), # Sprinter

    # 7.5 - Utrecht
    ("Utrecht", "Hilversum", {"time": 16, "type": "Sprinter"}),
    ("Utrecht", "Bilthoven", {"time": 9, "type": "Sprinter"}),
    ("Utrecht", "Zeist", {"time": 11, "type": "Sprinter"}),
    ("Utrecht", "Houten", {"time": 8, "type": "Sprinter"}),
    ("Utrecht", "Nieuwegein", {"time": 25, "type": "Bus"}),
    ("Utrecht", "Gorinchem", {"time": 39, "type": "Bus"}),

    # 7.6 - Bussum
    ("Bussum", "Almere", {"time": 18, "type": "Sprinter"}),
    ("Bussum", "Hilversum", {"time": 9, "type": "Sprinter"}),
    ("Bussum", "Huizen", {"time": 20, "type": "Bus"}),

    # 7.7 - Almere - No more connections

    # 7.8 - Leiden
    ("Leiden", "Noordwijk", {"time": 25, "type": "Bus"}),
    ("Leiden", "Katwijk", {"time": 14, "type": "Bus"}),
    ("Leiden", "Den Haag", {"time": 11, "type": "IC"}),
    ("Leiden", "Alphen aan den Rijn", {"time": 13, "type": "Sprinter"}),

    # 7.9 - Rotterdam
    ("Rotterdam", "Berkel en Rodenrijs", {"time": 11, "type": "Metro"}),
    ("Rotterdam", "Schiedam", {"time": 4, "type": "Sprinter"}),
    ("Rotterdam", "Spijkenisse", {"time": 29, "type": "Metro"}),
    ("Rotterdam", "Middelharnis", {"time": 70, "type": "Bus"}),
    ("Rotterdam", "Oud-Beijerland", {"time": 55, "type": "Bus"}),
    ("Rotterdam", "Barendrecht", {"time": 13, "type": "Sprinter"}),
    ("Rotterdam", "Krimpen aan den IJssel", {"time": 29, "type": "Bus"}),
    ("Rotterdam", "Capelle aan den IJssel", {"time": 13, "type": "Sprinter"}),  

    # 7.10 - Alphen aan den Rijn
    ("Alphen aan den Rijn", "Zoetermeer", {"time": 43, "type": "Bus"}),
    ("Alphen aan den Rijn", "Gouda", {"time": 22, "type": "Sprinter"}),

    ########################################
    
    # 8.1 - Gouda
    ("Gouda", "Zoetermeer", {"time": 11, "type": "IC"}),
    ("Gouda", "Capelle aan den IJssel", {"time": 10, "type": "Sprinter"}),

    # 8.2 - Hilversum
    ("Hilversum", "Amersfoort", {"time": 11, "type": "IC"}),
    ("Hilversum", "Huizen", {"time": 27, "type": "Bus"}),
    ("Hilversum", "Soest", {"time": 38, "type": "Sprinter"}),

    # 8.3 - Bilthoven
    ("Bilthoven", "Soest", {"time": 10, "type": "Sprinter"}),
    ("Bilthoven", "Amersfoort", {"time": 12, "type": "Sprinter"}),
    ("Bilthoven", "Zeist", {"time": 39, "type": "Bus"}),
    
    # 8.4 - Zeist
    ("Zeist", "Houten", {"time": 20, "type": "Bus"}),
    ("Zeist", "Veenendaal", {"time": 18, "type": "Sprinter"}),
    
    ("Zeist", "Amersfoort", {"time": 40, "type": "Bus"}),

    # 8.5 - Houten
    ("Houten", "Nieuwegein", {"time": 24, "type": "Bus"}),

    # 8.6 - Nieuwegein - No more connections

    # 8.7 - Gorinchem
    ("Gorinchem", "Dordrecht", {"time": 26, "type": "Sprinter"}),
    
    # 8.7 - Huizen - No more connections

    # 8.8 - Noordwijk
    ("Noordwijk", "Katwijk", {"time": 25, "type": "Bus"}),

    # 8.9 - Katwijk - No more connections

    # 8.10 - Den Haag
    ("Den Haag", "Leidschendam", {"time": 7, "type": "Metro"}),
    ("Den Haag", "Zoetermeer", {"time": 12, "type": "Sprinter"}),
    ("Den Haag", "Rijswijk", {"time": 10, "type": "Sprinter"}),

    # 8.11 - Pijnacker-Nootdorp
    ("Pijnacker-Nootdorp", "Leidschendam", {"time": 10, "type": "Metro"}),
    ("Pijnacker-Nootdorp", "Delft", {"time": 22, "type": "Bus"}),
    ("Pijnacker-Nootdorp", "Zoetermeer", {"time": 14, "type": "Bus"}),
    ("Pijnacker-Nootdorp", "Berkel en Rodenrijs", {"time": 5, "type": "Metro"}),

    # 8.12 - Schiedam
    ("Schiedam", "Delft", {"time": 8, "type": "IC"}),
    ("Schiedam", "Naaldwijk", {"time": 26, "type": "Bus"}),
    ("Schiedam", "Vlaardingen", {"time": 7, "type": "Metro"}),
    ("Schiedam", "Spijkenisse", {"time": 20, "type": "Metro"}),

    # 8.13 - Spijkenisse
    ("Spijkenisse", "Middelharnis", {"time": 79, "type": "Bus"}),
    
    # 8.14 - Middelharnis - No more connections

    # 8.15 - Oud-Beijerland
    ("Oud-Beijerland", "Barendrecht", {"time": 41, "type": "Bus"}),
    
    # 8.16 - Barendrecht
    ("Barendrecht", "Zwijndrecht", {"time": 6, "type": "Sprinter"}),
    ("Barendrecht", "Ridderkerk", {"time": 18, "type": "Bus"}),
    
    # 8.17 - Krimpen aan den IJssel - No more connections

    # 8.18 - Capelle aan den IJssel - No more connections

    # 8.19 - Zoetermeer
    ("Zoetermeer", "Leidschendam", {"time": 25, "type": "Tram"}),


    ########################################

    # 9.1 - Berkel en Rodenrijs - No more connections

    # 9.2 - Amersfoort
    ("Amersfoort", "Soest", {"time": 20, "type": "Bus"}),
    ("Amersfoort", "Veenendaal", {"time": 48, "type": "Bus"}),

    # 9.3 - Soest - No more connections

    # 9.4 - Veenendaal - No more connections

    # 9.5 - Leidschendam - No more connections

    # 9.6 - Dordrecht
    ("Dordrecht", "Zwijndrecht", {"time": 3, "type": "Sprinter"}),
    ("Dordrecht", "Ridderkerk", {"time": 32, "type": "Bus"}),

    # 9.7 - Rijswijk
    ("Rijswijk", "Delft", {"time": 4, "type": "Sprinter"}),
    ("Rijswijk", "Naaldwijk", {"time": 25, "type": "Bus"}),

    # 9.8 - Delft
    ("Delft", "Den Haag", {"time": 31, "type": "Tram"}),
    ("Delft", "Rotterdam", {"time": 38, "type": "Bus"}),
    ("Delft", "Naaldwijk", {"time": 32, "type": "Bus"}),

    # 9.9 - Naaldwijk
    ("Naaldwijk", "Vlaardingen", {"time": 41, "type": "Bus"}),
 
    # 9.10 - Vlaardingen - No more connections

    # 9.11 - Zwijndrecht
    ("Zwijndrecht", "Ridderkerk", {"time": 30, "type": "Bus"}),

    # 9.12 - Ridderkerk - No more connections
]

population_dict = {
    "Amsterdam": 934526,
    "Rotterdam": 672960,
    "Den Haag": 568945,
    "Utrecht": 376757,
    "Almere": 229574,
    "Haarlem": 168743,
    "Schiphol": 165255,  # Haarlemmermeer
    "Amersfoort": 163298,
    "Zaandam": 162828,   # Zaanstad
    "Leiden": 130638,
    "Zoetermeer": 129862,
    "Dordrecht": 122796,
    "Alphen aan den Rijn": 115773,
    "Alkmaar": 112896,
    "Delft": 110173,
    "Purmerend": 95912,
    "Amstelveen": 95822,
    "Hilversum": 94393,  # fixed typo from table
    "Heerhugowaard": 90747,  # Dijk en Waard
    "Spijkenisse": 88341,    # Nissewaard (approx, municipality used)
    "Schiedam": 82232,
    "Vlaardingen": 77260,
    "Gouda": 76514,
    "Hoorn": 76036,
    "Veenendaal": 70352,
    "IJmuiden": 70026,  # Velsen
    "Capelle aan den IJssel": 68624,
    "Katwijk": 67089,
    "Nieuwegein": 66788,
    "Zeist": 66671,
    "Bussum": 61003,  # Gooise Meren
    "Rijswijk": 60717,
    "Pijnacker-Nootdorp": 58126,
    "Krimpen aan den IJssel": 57798,  # Krimpenerwaard
    "Den Helder": 56662,
    "Woerden": 53976,
    "Middelharnis": 52185,  # Goeree-Overflakkee
    "Houten": 50945,
    "Barendrecht": 48550,
    "Schagen": 48378,
    "Soest": 47999,
    "Ridderkerk": 47999,
    "Medemblik": 45934,
    "Noordwijk": 45929,
    "Zwijndrecht": 44669,
    "Bilthoven": 43792,  # De Bilt
    "Beverwijk": 43040,
    "Huizen": 41196,
    "Heemskerk": 39380,
    "Gorinchem": 38842,
    "Naaldwijk": 116916,  # Westland
    "Oud-Beijerland": 90747,  # Hoeksche Waard
    "Leidschendam": 78318,  # Leidschendam-Voorburg
    "Berkel en Rodenrijs": 66064,  # Lansingerland
    "Vianen": 0,
    "Abcoude": 0,
}

G = nx.Graph()

G.add_nodes_from(pos.keys())
G.add_edges_from(edges)
edge_colors = []
for u, v in G.edges():
    if G[u][v]["type"] == "IC":
        edge_colors.append("green")
    elif G[u][v]["type"] == "Sprinter":
        edge_colors.append("yellow")
    elif G[u][v]["type"] == "Metro":
        edge_colors.append("blue")
    else:
        edge_colors.append("red")  # For bus or other types

### PLOT THE NETWORK
plt.figure(figsize=(12, 12))

def clean_name(name):
    return name.split(",")[0] if "," in name else name

labels = {node: clean_name(node) for node in G.nodes()}
label_pos = {k: (v[0], v[1] - 0.01) for k, v in pos.items()}
IC_edges = [(u, v) for u, v in G.edges() if G[u][v]["type"] == "IC"]
Sprinter_edges = [(u, v) for u, v in G.edges() if G[u][v]["type"] == "Sprinter"]
Metro_edges = [(u, v) for u, v in G.edges() if G[u][v]["type"] == "Metro"]
Bus_edges = [(u, v) for u, v in G.edges() if G[u][v]["type"] not in ["IC", "Sprinter", "Metro"]]

nx.draw_networkx_nodes(G, pos, node_size=80, node_color="black")
nx.draw_networkx_edges(G, pos, edgelist=IC_edges, edge_color="green", width=2, label="IC")
nx.draw_networkx_edges(G, pos, edgelist=Sprinter_edges, edge_color="orange", width=2, label="Sprinter")
nx.draw_networkx_edges(G, pos, edgelist=Metro_edges, edge_color="blue", width=2, label="Metro")
nx.draw_networkx_edges(G, pos, edgelist=Bus_edges, edge_color="red", width=1, style="dashed", label="Bus")

nx.draw_networkx_labels(
    G,
    label_pos,
    labels=labels,
    font_size=7,
    bbox=dict(facecolor='white', edgecolor='none', pad=0.2) 
)

plt.title("Randstad Transport Network", fontsize=16)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend()
plt.axis("off")
plt.annotate(
    'N',
    xy=(0.95, 0.15),
    xytext=(0.95, 0.03),
    xycoords='axes fraction',
    arrowprops=dict(facecolor='black', width=3, headwidth=10),
    ha='center', va='center', fontsize=12, fontweight='bold'
)

def plot_scale(size_km=20):
    scale_deg = size_km / 111  # rough conversion
    x_min, x_max = plt.xlim()
    y_min, y_max = plt.ylim()

    x_start = x_min + 0.05 * (x_max - x_min)
    y_start = y_min + 0.03 * (y_max - y_min)

    plt.plot([x_start, x_start + scale_deg], [y_start, y_start], color='black', linewidth=3)
    plt.text(x_start + scale_deg / 2, y_start + 0.01, f"{size_km} km", ha='center')
plot_scale(20)
plt.tight_layout()
plt.show()

## METRICS CALCULATION
closeness = nx.closeness_centrality(G, distance="time")
betweenness = nx.betweenness_centrality(G, weight="time")
equity_raw = dict(nx.all_pairs_dijkstra_path_length(G, cutoff=90, weight='time'))
equity = {}
for city, reachable in equity_raw.items():
    equity[city] = len(reachable)


## Bar Plots:
closeness_sorted = dict(sorted(closeness.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(closeness_sorted.keys()), list(closeness_sorted.values()))
plt.xticks(rotation=90)
plt.title("Closeness Centrality Score per Node (Metric Evaluation)")
plt.xlabel("")
plt.ylabel("Closeness Centrality")
plt.tight_layout()
plt.show()

betweenness_sorted = dict(sorted(betweenness.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(betweenness_sorted.keys()), list(betweenness_sorted.values()))
plt.xticks(rotation=90)
plt.title("Betweenness Centrality Score per Node (Metric Evaluation)")
plt.xlabel("")
plt.ylabel("Betweenness Centrality")
plt.tight_layout()
plt.show()

equity_sorted = dict(sorted(equity.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(equity_sorted.keys()), list(equity_sorted.values()))
plt.xticks(rotation=90)
plt.title("Equity Score per Node (Metric Evaluation)")
plt.xlabel("")
plt.ylabel("Equity (Reachable Nodes within 90 mins)")
plt.tight_layout()
plt.show()


# Normalizing function
def normalize(metric_dict):
    values = list(metric_dict.values())
    min_v = min(values)
    max_v = max(values)
    return {
        k: (v - min_v) / (max_v - min_v) if max_v != min_v else 0
        for k, v in metric_dict.items()
    }

bet_norm = normalize(betweenness)
clo_norm = normalize(closeness)
eq_norm  = normalize(equity)
avg_score = {}
for node in G.nodes():
    avg_score[node] = (
        bet_norm[node] +
        clo_norm[node] +
        eq_norm[node]
    ) / 3

def rank_dict_ties(d):
    # Sort by value (descending)
    sorted_items = sorted(d.items(), key=lambda x: x[1], reverse=True)
    
    ranks = {}
    current_rank = 1
    
    for i, (node, value) in enumerate(sorted_items):
        if i > 0 and value < sorted_items[i-1][1]:
            current_rank = i + 1  # only increase rank when value decreases
        
        ranks[node] = current_rank
    
    return ranks

rank_bet = rank_dict_ties(betweenness)
rank_clo = rank_dict_ties(closeness)
rank_eq  = rank_dict_ties(equity)
rank_avg = rank_dict_ties(avg_score)


## DATA FRANE FOR TABLE
df = pd.DataFrame({
    "betweenness": betweenness,
    "closeness": closeness,
    "equity": equity,
    "avg_score": avg_score,
    "rank_avg": rank_avg,
    "rank_bet": rank_bet,
    "rank_clo": rank_clo,
    "rank_eq": rank_eq
})

df = df.sort_values("avg_score", ascending=False)

print(df)

## DATA FRAME FOR HEATMAP
df2 = pd.DataFrame({
    # "City": list(rank_eq.keys()),
    "$E_x$": rank_eq,   # equity rank
    "$C_x$": rank_clo,  # closeness rank
    "$B_x$": rank_bet,  # betweenness rank
    "Avg": rank_avg   # average rank
})

df2 = df2.sort_values("Avg")
df2 = df2.drop(columns=["Avg"])
df2 = df2.head(10)


## PLOT HEAT MAP
plt.figure(figsize=(12, 5))
ax = sns.heatmap(
    df2,
    annot=True,          # show numbers inside cells
    fmt="d",            # integer format
    cmap="RdYlGn_r",    # green = good (low rank), red = bad
    linewidths=0.5,
    cbar_kws={"label": "Rank"}
)

custom_metric_labels = ["$E_x$", "$C_x$", "$B_x$"]
ax.set_xticklabels(custom_metric_labels, rotation=45, ha="right")
plt.ylabel("")

plt.title("Metric Scores for Transit Network", fontsize=16)
plt.tight_layout()
plt.show()


## Population Metrics

def weighted_closeness(G, population_dict):
    closeness_pop = {}
    all_paths = dict(nx.all_pairs_dijkstra_path_length(G, weight="time"))
    
    total_pop = sum(population_dict.values())

    for node, paths in all_paths.items():
        total_dist = 0
        
        for dest, dist in paths.items():
            if dest != node:
                total_dist += dist * population_dict.get(dest, 0)
        
        closeness_pop[node] = (total_pop / total_dist) if total_dist > 0 else 0

    return closeness_pop

def weighted_betweenness(G, population_dict):
    betweenness_pop = {n: 0 for n in G.nodes()}
    all_paths = dict(nx.all_pairs_dijkstra_path(G, weight="time"))

    for node, paths in all_paths.items():
        for dest, path in paths.items():
            if node == dest:
                continue

            pop_weight = population_dict.get(node, 0) * population_dict.get(dest, 0)

            # exclude endpoints
            for node in path[1:-1]:
                betweenness_pop[node] += pop_weight

    return betweenness_pop


def weighted_equity(G, population_dict, cutoff=90):
    path_lengths = dict(nx.all_pairs_dijkstra_path_length(G, cutoff=cutoff, weight="time"))
    
    equity_pop = {}

    for node, paths in path_lengths.items():
        equity_pop[node] = sum(
            population_dict.get(dest, 0)
            for dest in paths
        )

    return equity_pop

b_pop = weighted_betweenness(G, population_dict)
c_pop = weighted_closeness(G, population_dict)
e_pop = weighted_equity(G, population_dict)

## Bar Plots:
c_pop_sorted = dict(sorted(c_pop.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(c_pop_sorted.keys()), list(c_pop_sorted.values()))
plt.xticks(rotation=90)
plt.title("Closeness Centrality Score per Node (Performance Evaluation)")
plt.xlabel("")
plt.ylabel("Closeness Centrality")
plt.tight_layout()
plt.show()

b_pop_sorted = dict(sorted(b_pop.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(b_pop_sorted.keys()), list(b_pop_sorted.values()))
plt.xticks(rotation=90)
plt.title("Betweenness Centrality Score per Node (Performance Evaluation)")
plt.xlabel("")
plt.ylabel("Betweenness Centrality")
plt.tight_layout()
plt.show()

e_pop_sorted = dict(sorted(e_pop.items(), key=lambda x: x[1], reverse=True))
plt.figure(figsize=(14, 6))
plt.bar(list(e_pop_sorted.keys()), list(e_pop_sorted.values()))
plt.xticks(rotation=90)
plt.title("Equity Score per Node (Performance Evaluation)")
plt.xlabel("")
plt.ylabel("Equity (Reachable Population within 90 mins)")
plt.tight_layout()
plt.show()

b_pop_norm = normalize(b_pop)
c_pop_norm = normalize(c_pop)
e_pop_norm = normalize(e_pop)

avg_pop_score = {}

for node in G.nodes():
    avg_pop_score[node] = (
        b_pop_norm[node] +
        c_pop_norm[node] +
        e_pop_norm[node]
    ) / 3

rank_b_pop = rank_dict_ties(b_pop)
rank_c_pop = rank_dict_ties(c_pop)
rank_e_pop  = rank_dict_ties(e_pop)
rank_avg_pop = rank_dict_ties(avg_pop_score)

## DATA FRAME FOR TABLE
df3 = pd.DataFrame({
    "betweenness": b_pop,
    "closeness": c_pop,
    "equity": e_pop,
    "avg_score": avg_pop_score,
    "rank_avg": rank_avg_pop,
    "rank_bet": rank_b_pop,
    "rank_clo": rank_c_pop,
    "rank_eq": rank_e_pop
})

df3 = df3.sort_values("avg_score", ascending=False)

print(df3)


## DATA FRAME FOR HEATMAP
df4 = pd.DataFrame({
    # "City": list(rank_eq.keys()),
    "$E_x$": rank_e_pop,   # equity rank
    "$C_x$": rank_c_pop,  # closeness rank
    "$B_x$": rank_b_pop,  # betweenness rank
    "Avg": rank_avg_pop   # average rank
})

df4 = df4.sort_values("Avg")
df4 = df4.drop(columns=["Avg"])
df4 = df4.head(10)


## PLOT HEAT MAP
plt.figure(figsize=(12, 5))
ax = sns.heatmap(
    df4,
    annot=True,          # show numbers inside cells
    fmt="d",            # integer format
    cmap="RdYlGn_r",    # green = good (low rank), red = bad
    linewidths=0.5,
    cbar_kws={"label": "Rank"}
)

custom_metric_labels = ["$E_x$", "$C_x$", "$B_x$"]
ax.set_xticklabels(custom_metric_labels, rotation=45, ha="right")
plt.ylabel("")

plt.title("Performance Scores for Transit Network", fontsize=16)
plt.tight_layout()
plt.show()

#### PART 3 #######

b_centrality_edge_pop = {tuple(sorted(edge)): 0 for edge in G.edges()}
all_paths = dict(nx.all_pairs_shortest_path(G))
for source, paths in all_paths.items():
    for target, path in paths.items():
        if source == target:
            continue
        pop_weight = population_dict.get(clean_name(source), 0) * population_dict.get(clean_name(target), 0)
        for i in range(len(path)-1):
            edge = tuple(sorted((path[i], path[i+1])))
            b_centrality_edge_pop[edge] += pop_weight
max_B = max(b_centrality_edge_pop.values())
b_centrality_edge_pop_norm = {edge: val / max_B for edge, val in b_centrality_edge_pop.items()}

total_pop = sum([v for v in population_dict.values() if v > 0])
P_frac_dict = {}
for u, v in G.edges():
    edge = tuple(sorted((u, v)))
    P_frac = (population_dict.get(clean_name(u), 0) + population_dict.get(clean_name(v), 0)) / (2 * total_pop)
    P_frac_dict[edge] = P_frac 
alpha = max(P_frac_dict.values()) / (1 + max(P_frac_dict.values()))

S_dict = {}
for u, v in G.edges():
    edge = tuple(sorted((u, v)))
    B_norm = b_centrality_edge_pop_norm[edge]
    P_frac = P_frac_dict[edge]
    S_dict[edge] = alpha * B_norm + (1 - alpha) * P_frac

def compute_edge_probabilities(S_dict, rho):
    total_S = sum(S_dict.values())
    P_dict = {edge: (rho * len(S_dict) / total_S) * S for edge, S in S_dict.items()}
    P_dict = {edge: min(p, 1.0) for edge, p in P_dict.items()}  # cap at 1
    return P_dict
P_dict_5 = compute_edge_probabilities(S_dict, rho=0.05)
P_dict_10 = compute_edge_probabilities(S_dict, rho=0.10)
P_dict_15 = compute_edge_probabilities(S_dict, rho=0.15)

def simulate_removals(G, P_dict, population_dict, n_runs=100, cutoff=90):
    edges = list(G.edges())
    results = []
    for run in range(n_runs):
        G_copy = G.copy()
        removed_edges = [e for e in edges if random.random() < P_dict[tuple(sorted(e))]]
        G_copy.remove_edges_from(removed_edges)
        betweenness_w = weighted_betweenness(G_copy, population_dict)
        closeness_w = weighted_closeness(G_copy, population_dict)
        equity_w = weighted_equity(G_copy, population_dict, cutoff=cutoff)
        for node in G_copy.nodes():
            results.append({
                'run': run,
                'node': node,
                'removed_edges': removed_edges,
                'num_removed': len(removed_edges),
                'betweenness_norm': betweenness_w.get(node, 0),
                'closeness': closeness_w.get(node, 0),
                'equity': equity_w.get(node, 0)
            })
    results_df = pd.DataFrame(results)
    return results_df

results_5 = simulate_removals(G, P_dict_5, population_dict, n_runs=200)
results_10 = simulate_removals(G, P_dict_10, population_dict, n_runs=200)
results_15 = simulate_removals(G, P_dict_15, population_dict, n_runs=200)

result_cols = ['betweenness_norm', 'closeness', 'equity']

# Get average values per node
avg_5 = results_5.groupby('node')[result_cols].median().reset_index()
avg_10 = results_10.groupby('node')[result_cols].median().reset_index()
avg_15 = results_15.groupby('node')[result_cols].median().reset_index()

# Apply ranking
def rank_score(df, cols):
    score_df = df.copy()
    for col in cols:
        score_df[col + "_score"] = df[col].rank(ascending=False, method="min").astype(int)
    score_df["avg_score"] = score_df[[col + "_score" for col in cols]].mean(axis=1)
    return score_df

ranked_5 = rank_score(avg_5, result_cols)
ranked_10 = rank_score(avg_10, result_cols)
ranked_15 = rank_score(avg_15, result_cols)

# Apply clean names
for df in [ranked_5, ranked_10, ranked_15]:
    df['node'] = df['node'].apply(clean_name)

    
from collections import Counter
runs_5 = results_15.groupby('run')['removed_edges'].first()
all_removed_edges = [
tuple(sorted(edge)) 
for edges in runs_5 
for edge in edges
]

# Step 3: count
edge_counts = Counter(all_removed_edges)

# Step 4: to DataFrame
edge_counts_df = pd.DataFrame(edge_counts.items(), columns=['edge', 'count'])
edge_counts_df = edge_counts_df.sort_values(by='count', ascending=False)

baseline_cols = ['ReachablePop_score', 'Closeness Centrality_score', 'Betweenness Centrality_score', 'avg_score']
scenario_cols = ['equity_score', 'closeness_score', 'betweenness_norm_score', 'avg_score']
common_cols   = ['ReachablePop_score', 'Closeness_score', 'Betweenness_score', 'avg_score']
def prepare_baseline(df):
    df = df.reset_index().rename(columns={'City': 'node'})
    df = df[['node'] + baseline_cols].copy()
    df.columns = ['node'] + common_cols
    return df
def prepare_scenario(df):
    df = df[['node'] + scenario_cols].copy()
    df.columns = ['node'] + common_cols
    return df
def rerank(df, scenario_name):
    result = df[['node', 'avg_score']].copy()
    result['avg_score'] = result['avg_score'].rank(ascending=True, method='min').astype(int)
    result = result.rename(columns={'avg_score': scenario_name})
    return result.set_index('node')

communities = nx.community.label_propagation_communities(G)
community_index = {n: i for i, com in enumerate(communities) for n in com}
num_communities = len(communities)
cmap = cm.get_cmap("inferno", num_communities)

sorted_equity = sorted(e_pop.items(), key=lambda x: x[1], reverse=True)
df_pop = pd.DataFrame(sorted_equity, columns=["City", "ReachablePop"])
df_pop["Betweenness Centrality"] = df_pop["City"].map(b_pop)
df_pop["Closeness Centrality"] = df_pop["City"].map(c_pop)
df_pop["City"] = df_pop["City"].apply(clean_name)
node_color_map = {n: cmap(community_index[n]) for n in G.nodes()}
df_pop["Color"] = df_pop["City"].map({clean_name(k): v for k, v in node_color_map.items()})
cols_pop = ["ReachablePop", "Closeness Centrality", "Betweenness Centrality"]
df_pop = df_pop.drop(df_pop[df_pop["City"].isin(["Abcoude", "Vianen"])].index)
df_pop = rank_score(df_pop, cols_pop)

def normalize(col):
    return (col - col.min()) / (col.max() - col.min())

df_pop["ReachablePop_norm"] = normalize(df_pop["ReachablePop"])
df_pop["Betweenness_norm"] = normalize(df_pop["Betweenness Centrality"])
df_pop["Closeness_norm"] = normalize(df_pop["Closeness Centrality"])
df_sorted_pop = df_pop.sort_values("avg_score", ascending=True) 

baseline = prepare_baseline(df_sorted_pop)
s5  = prepare_scenario(ranked_5)
s10 = prepare_scenario(ranked_10)
s15 = prepare_scenario(ranked_15)
ranked_combined = (
    rerank(baseline, 'Baseline')
    .join(rerank(s5,  '5%'))
    .join(rerank(s10, '10%'))
    .join(rerank(s15, '15%'))
)
ranked_combined['mean_rank'] = ranked_combined.mean(axis=1)
top10 = ranked_combined.nsmallest(10, 'mean_rank').drop(columns='mean_rank')

plt.figure(figsize=(12, 4))
ax = sns.heatmap(
    top10,
    cmap="RdYlGn_r",
    annot=True,
    fmt="d",
    linewidths=0.5,
    cbar_kws={'label': 'Rank'}
)
ax.set_xticklabels(['Baseline', '5%', '10%', '15%'], rotation=45, ha="right")
plt.title("Best Performing Nodes over Robustness Scenarios")
plt.ylabel("")
plt.tight_layout()
plt.show()

metrics = {
    'Reachable Population': ('ReachablePop_score', 'equity_score'),
    'Closeness Centrality': ('Closeness Centrality_score', 'closeness_score'),
    'Betweenness Centrality': ('Betweenness Centrality_score', 'betweenness_norm_score'),
}

# Prepare baseline and scenarios once
b   = prepare_baseline(df_sorted_pop)
s5  = prepare_scenario(ranked_5)
s10 = prepare_scenario(ranked_10)
s15 = prepare_scenario(ranked_15)

# Function to rerank a metric
def rerank_metric(df, scenario_name, col):
    result = df[['node', col]].copy()
    result[col] = result[col].rank(ascending=True, method='min').astype(int)
    return result.rename(columns={col: scenario_name}).set_index('node')

for metric_name, (baseline_col, scenario_col) in metrics.items():
    # Choose correct column
    common_col = common_cols[list(baseline_cols).index(baseline_col)] if baseline_col in baseline_cols else scenario_col

    # Combine baseline and scenarios
    combined_metric = (
        rerank_metric(b,   'Baseline', common_col)
        .join(rerank_metric(s5,  '5%',      common_col))
        .join(rerank_metric(s10, '10%',     common_col))
        .join(rerank_metric(s15, '15%',     common_col))
    )

    # Calculate mean rank and get top 15 nodes
    combined_metric['mean_rank'] = combined_metric.mean(axis=1)
    top15_metric = combined_metric.nsmallest(15, 'mean_rank').drop(columns='mean_rank')

    # Plot heatmap
    plt.figure(figsize=(12,4))
    sns.heatmap(
        top15_metric,
        cmap="RdYlGn_r",
        annot=True,
        fmt="d",
        linewidths=0.5,
        cbar_kws={'label': 'Rank'}
    )
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()
