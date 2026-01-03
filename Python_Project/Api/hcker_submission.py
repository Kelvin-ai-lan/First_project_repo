import requests
import json # type: ignore

# Make an Api call, and store the response.

url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code : {r.status_code}")

# Process information about each submission.
submission_ids = r.json()
submissions_dicts = []
for submission_id in submission_ids[:30]:
    # Make a separate API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id : {submission_id}\tstatus : {r.status_code}")
    response_dict = r.json()

    # Build a dictionary for each article.
    submission_dict = {
        'title' : response_dict['title'],
        'hn_link' : f"https://news.ycombinator.com/item?id={submission_id}",
        'comments' : response_dict['descendants'] if 'descendants' in response_dict else 0,
    }
    submissions_dicts.append(response_dict)

    submission_dict['comments'] = response_dict.get('descendants', 0)
    print(f"\nTitle : {submission_dict['title']}")
    print(f"Discussion link : {submission_dict['hn_link']}")
    print(f"Comments : {submission_dict['comments']}")