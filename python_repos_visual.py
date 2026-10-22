import requests
import plotly.express as px 

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status Code: {r.status_code}")

response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")

repo_dicts = response_dict['items']
repo_links, stars, hover_texts = [] , [] , []
for repo_dict in repo_dicts:
    repo_name = repo_dict['name']
    repo_url = repo_dict['html_url']
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)
    stars.append(repo_dict['stargazers_count'])
    
    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_texts.append(f"{owner}<br />{description}")
       
    
title = "Most-Starred Python Projects on GitHub"
labels = {"x": "Repository", "y": "Stars"}    
fig = px.bar(x=repo_links, y=stars, title=title, labels=labels, hover_data={"hover_texts": hover_texts})
fig.update_layout(title_font_size=28, xaxis_title_font_size=20, yaxis_title_font_size=20)
fig.update_traces(marker_color='steelblue', marker_opacity=0.6)
fig.write_image("images/python_repos.png")
fig.show()    
