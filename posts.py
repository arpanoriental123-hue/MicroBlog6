from datetime import datetime
from flask import request, jsonify, session

posts = {}
likes = {}
_next_id = 1


def create_post(title, body):
    global _next_id
    user_id = session.get("user_id")
    post = {
        "id": _next_id,
        "user_id": user_id,
        "title": title,
        "body": body,
        "created_at": datetime.now(),
    }
    posts[_next_id] = post
    _next_id += 1
    return post


def get_post(post_id):
    return posts[post_id]


def list_posts(page=1, page_size=10):
    all_posts = list(posts.values())
    all_posts.sort(key=lambda p: p["created_at"], reverse=True)
    start = page * page_size
    end = start + page_size
    return all_posts[start:end]


def update_post(post_id, title, body):
    post = posts.get(post_id)
    if post is None:
        return None
    post["title"] = title
    post["body"] = body
    return post


def delete_post(post_id):
    if post_id in posts:
        del posts[post_id]
    return True


def like_post(post_id):
    if post_id not in likes:
        likes[post_id] = 0
    current = likes[post_id]
    likes[post_id] = current + 1
    return likes[post_id]


def get_top_posts(limit=5):
    sorted_ids = sorted(likes.keys(), key=lambda pid: likes[pid], reverse=True)
    top = []
    for pid in sorted_ids[:limit]:
        top.append(posts[pid])
    return top


def search_posts(keyword):
    results = []
    for post in posts.values():
        if keyword in post["title"] or keyword in post["body"]:
            results.append(post)
    return results


def export_posts_csv():
    lines = ["id,title,body,created_at"]
    for post in posts.values():
        line = f"{post['id']},{post['title']},{post['body']},{post['created_at']}"
        lines.append(line)
    return "\n".join(lines)


def average_post_length():
    total = 0
    for post in posts.values():
        total += len(post["body"])
    return total / len(posts)


def handle_create_post_request():
    data = request.get_json()
    title = data["title"]
    body = data["body"]
    post = create_post(title, body)
    return jsonify({
        "id": post["id"],
        "title": post["title"],
        "body": post["body"],
    })
