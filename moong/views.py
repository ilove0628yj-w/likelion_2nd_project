from django.shortcuts import render, redirect
from .models import Meeting
from django.contrib.auth.decorators import login_required

def toggle_participation(request, meeting_id):
    meeting = get_object_or_404(Meeting, id=meeting_id)
    user = request.user

    if meeting.participants.filter(id=user.id).exists():
        # 이미 참여 중이면 취소
        meeting.participants.remove(user)
    else:
        # 참여 중이 아니면 추가
        meeting.participants.add(user)
    
    return redirect('meeting_detail', meeting_id=meeting.id)