from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def test_team_creation(self):
        team = Team.objects.create(name='Test Team', universe='Test')
        self.assertEqual(str(team), 'Test Team')
    def test_user_creation(self):
        team = Team.objects.create(name='Test Team2', universe='Test')
        user = User.objects.create(name='Test User', email='test@example.com', team=team)
        self.assertEqual(str(user), 'Test User')
    def test_activity_creation(self):
        team = Team.objects.create(name='Test Team3', universe='Test')
        user = User.objects.create(name='Test User2', email='test2@example.com', team=team)
        activity = Activity.objects.create(user=user, type='Run', duration=10, date='2025-12-02')
        self.assertEqual(str(activity), 'Test User2 - Run')
    def test_workout_creation(self):
        workout = Workout.objects.create(name='Test Workout', description='desc', difficulty='Easy')
        self.assertEqual(str(workout), 'Test Workout')
    def test_leaderboard_creation(self):
        team = Team.objects.create(name='Test Team4', universe='Test')
        user = User.objects.create(name='Test User3', email='test3@example.com', team=team)
        leaderboard = Leaderboard.objects.create(user=user, score=50)
        self.assertEqual(str(leaderboard), 'Test User3 - 50')
