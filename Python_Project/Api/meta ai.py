import requests
import plotly.graph_objects as go

# Fetch top story IDs
response = requests.get('https://hacker-news.firebaseio.com/v0/topstories.json')
story_ids = response.json()[:20]

# Fetch story details
stories = []
for story_id in story_ids:
    story_response = requests.get(f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json')
    story = story_response.json()
    stories.append({
        'title': story['title'],
        'url': f'https://news.ycombinator.com/item?id={story_id}',
        'comments': story.get('descendants', 0)
    })

# Sort stories by comment count
stories.sort(key=lambda x: x['comments'], reverse=True) # type: ignore

# Create bar chart
fig = go.Figure(data=[go.Bar(
    x=[story['title'] for story in stories],
    y=[story['comments'] for story in stories],
    text=[f"<a href='{story['url']}'>{story['title']}</a>" for story in stories],
    textposition='auto'
)])
fig.update_layout(title='Most Active Discussions on Hacker News', xaxis_title='Submission Title', yaxis_title='Number of Comments')
fig.show()