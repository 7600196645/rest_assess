from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Comment

class CommentAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.comment = Comment.objects.create(content="Initial content")

    def test_create_comment(self):
        response = self.client.post('/api/comments/', {'content': 'New comment'})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Comment.objects.count(), 2)

    def test_get_comment(self):
        response = self.client.get(f'/api/comments/{self.comment.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['content'], self.comment.content)

    def test_update_comment(self):
        response = self.client.put(f'/api/comments/{self.comment.id}/', {
            'content': 'Updated content'
        })
        self.assertEqual(response.status_code, 200)
        self.comment.refresh_from_db()
        self.assertEqual(self.comment.content, 'Updated content')

    def test_patch_comment(self):
        response = self.client.patch(f'/api/comments/{self.comment.id}/', {
            'content': 'Patched content'
        })
        self.assertEqual(response.status_code, 200)
        self.comment.refresh_from_db()
        self.assertEqual(self.comment.content, 'Patched content')

    def test_delete_comment(self):
        response = self.client.delete(f'/api/comments/{self.comment.id}/')
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Comment.objects.filter(id=self.comment.id).exists())

    def test_list_comments(self):
        Comment.objects.create(content='Another one')
        response = self.client.get('/api/comments/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
