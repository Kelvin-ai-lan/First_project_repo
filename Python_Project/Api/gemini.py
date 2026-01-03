import requests
from operator import itemgetter
import plotly.express as px

# 1. Make an API call and store the response.
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code: {r.status_code}")

# 2. Process information about each submission.
submission_ids = r.json()
submission_dicts = []

# Examine the first 20 submissions.
for submission_id in submission_ids[:20]:
    # Make a separate API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()
    
    # Build a dictionary for each article.
    # We use .get() to handle cases where a story might not have comments yet.
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"http://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict.get('descendants', 0),
    }
    submission_dicts.append(submission_dict)

# 3. Sort submissions by number of comments.
submission_dicts = sorted(submission_dicts, key=itemgetter('comments'), reverse=True)

# 4. Prepare data for plotting.
titles, comment_counts, links = [], [], []
for sd in submission_dicts:
    # Create an HTML link for the x-axis label.
    link = f"<a href='{sd['hn_link']}'>{sd['title'][:30]}...</a>"
    titles.append(link)
    comment_counts.append(sd['comments'])
    links.append(sd['hn_link'])

# 5. Make visualization.
fig = px.bar(
    x=titles, 
    y=comment_counts, 
    title="Most Active Discussions on Hacker News",
    labels={'x': 'Submission', 'y': 'Number of Comments'},
    hover_name=links
)

fig.update_layout(title_font_size=28, xaxis_tickangle=-45)
fig.show()