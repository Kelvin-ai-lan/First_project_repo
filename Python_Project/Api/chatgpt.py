import requests
from operator import itemgetter
from plotly import graph_objs as go

# 1. Get top stories IDs
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
r.raise_for_status()

submission_ids = r.json()[:20]  # first 20 submissions

# 2. Fetch details for each submission
submission_dicts = []

for submission_id in submission_ids:
    item_url = f'https://hacker-news.firebaseio.com/v0/item/{submission_id}.json'
    r = requests.get(item_url)
    r.raise_for_status()
    response_dict = r.json()

    submission_dict = {
        'title': response_dict.get('title', 'No title'),
        'comments': response_dict.get('descendants', 0),
        'link': f"https://news.ycombinator.com/item?id={submission_id}"
    }
    submission_dicts.append(submission_dict)

# 3. Sort by number of comments (descending)
submission_dicts.sort(key=itemgetter('comments'), reverse=True)

# 4. Prepare data for Plotly
titles = []
comment_counts = []
links = []

for submission in submission_dicts:
    titles.append(
        f"<a href='{submission['link']}'>{submission['title']}</a>"
    )
    comment_counts.append(submission['comments'])
    links.append(submission['link'])

# 5. Create bar chart
data = [{
    'type': 'bar',
    'x': titles,
    'y': comment_counts,
    'hovertext': links,
    'marker': {
        'color': 'rgb(60, 100, 150)',
        'line': {'width': 1.5, 'color': 'rgb(25, 25, 25)'}
    },
    'opacity': 0.7,
}]

my_layout = {
    'title': 'Most Active Hacker News Discussions (Top 20)',
    'xaxis': {
        'title': 'Submission',
        'tickfont': {'size': 10},
    },
    'yaxis': {
        'title': 'Number of Comments',
        'tickfont': {'size': 14},
    },
}

fig = {'data': data, 'layout': my_layout}
go.Figure(fig).show()
