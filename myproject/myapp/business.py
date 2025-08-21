from .models import Comment
from .serializers import CommentSerializer
from django.shortcuts import get_object_or_404

def list_comments():
    queryset = Comment.objects.all()
    return CommentSerializer(queryset, many=True).data

def get_comment(comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    return CommentSerializer(comment).data

def create_comment(data):
    serializer = CommentSerializer(data=data)
    serializer.is_valid(raise_exception=True)
    comment = serializer.save()
    return CommentSerializer(comment).data

def update_comment(comment_id, data):
    comment = get_object_or_404(Comment, id=comment_id)
    serializer = CommentSerializer(comment, data=data, partial=True)
    serializer.is_valid(raise_exception=True)
    updated = serializer.save()
    return CommentSerializer(updated).data

def delete_comment(comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    comment.delete()
    return {'deleted': True}
