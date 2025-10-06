from django.shortcuts import render
from datetime import datetime

# In-memory announcements list. Didi ka mabutang hin announcement.
ANNOUNCEMENTS = [
	{
		'id': 1,
		'title': 'Welcome to my Announcement Website',
		'content': 'This is the first announcement.',
		'pub_date': datetime(2025, 10, 6, 12, 0),
	},
	{
		'id': 2,
		'title': 'Jiro Cutieee',
		'content': '2nd announcement.',
		'pub_date': datetime(2025, 10, 5, 9, 30),
	},
	{
		'id': 3,
		'title': 'BSIT 3A is the Best',
		'content': 'Lezgoooo.',
		'pub_date': datetime(2025, 10, 1, 14, 0),
	},
]


def home(request):
	recent = ANNOUNCEMENTS[:3]
	return render(request, 'home.html', {'recent': recent})


def announcement_list(request):
	announcements = ANNOUNCEMENTS
	return render(request, 'announcements/list.html', {'announcements': announcements})


def announcement_detail(request, pk):
	ann = next((a for a in ANNOUNCEMENTS if a['id'] == pk), None)
	if not ann:
		return render(request, '404.html', status=404)
	return render(request, 'announcements/detail.html', {'announcement': ann})

