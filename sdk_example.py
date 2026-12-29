from moderation_sdk import ApiClient
from moderation_sdk.api.posts_api import PostsApi
from moderation_sdk.models.post_create import PostCreate

api = PostsApi(ApiClient())

post = api.create_post(PostCreate(title="From the SDK", content="A friendly post created with the Python SDK. " * 2))
print("Created:", post.id, post.status)
print("Submitted:", api.submit_post(post.id).status)
print("Published:", api.publish_post(post.id).status)
