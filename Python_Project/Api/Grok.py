import requests
import plotly.graph_objects as go
from plotly.subplots import make_subplots  # type: ignore

# 1. Get top stories IDs
top_stories_url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
response = requests.get(top_stories_url)
if response.status_code != 200:
    print("Error fetching top stories")
    exit()

submission_ids = response.json()[:20]  # first 20 submissions

# 2. Get details for each submission
submissions = []
base_url = 'https://hacker-news.firebaseio.com/v0/item/{}.json'

print("Fetching submission details...")

for i, sid in enumerate(submission_ids, 1):
    url = base_url.format(sid)
    try:
        resp = requests.get(url, timeout=6)
        if resp.status_code == 200:
            data = resp.json()
            if data is None:
                continue
                
            title = data.get('title', 'No title')
            # Use empty string if no comments yet
            comments = data.get('descendants', 0)  # number of comments
            item_url = f"https://news.ycombinator.com/item?id={sid}"
            
            submissions.append({
                'title': title,
                'comments': comments,
                'url': item_url,
                'id': sid
            })
            
            print(f"{i:2d}/{len(submission_ids)} - {title[:60]}...")
        else:
            print(f"Failed to get item {sid}")
            
    except Exception as e:
        print(f"Error fetching {sid}: {e}")

# 3. Sort by number of comments (most active discussions)
submissions.sort(key=lambda x: x['comments'], reverse=True) # type: ignore

# 4. Prepare data for Plotly
titles = [s['title'] for s in submissions]
comments_count = [s['comments'] for s in submissions]
urls = [s['url'] for s in submissions]

# Shorten very long titles for better visualization
display_titles = [t[:70] + '...' if len(t) > 70 else t for t in titles]

# 5. Create interactive bar chart
fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=comments_count,
        y=display_titles,
        orientation='h',
        marker_color='rgb(0, 128, 255)',
        hovertemplate=(
            '<b>%{y}</b><br>' +
            'Comments: %{x}<br>' +
            '<a href="%{customdata}" target="_blank">Open discussion →</a>' +
            '<extra></extra>'
        ),
        customdata=urls
    )
)

# Layout settings
fig.update_layout(
    title='Hacker News - Most Active Discussions (Top 20 - by Comments)',
    title_x=0.5,
    xaxis_title='Number of Comments',
    yaxis_title='Submission Title',
    height=900,
    margin=dict(l=20, r=20, t=80, b=40),
    plot_bgcolor='rgba(240,240,240,0.8)',
    paper_bgcolor='white',
    font=dict(family="Segoe UI, Arial", size=12)
)

# Make bars clickable (open link in new tab)
fig.update_traces(
    hoverlabel=dict(bgcolor="white", font_size=13),
    selector=dict(type='bar')
)

# Show the plot
fig.show()

# Optional: save to HTML file (very useful!)
fig.write_html("hn_most_active_discussions.html", 
               include_plotlyjs='cdn',
               config={'displayModeBar': True})
print("\nInteractive chart saved as: hn_most_active_discussions.html")