from datetime import UTC, datetime
from uuid import UUID

from app.users.models import User, UserProfile


def test_user_defaults_create_uuid_and_timestamps():
    user = User(email="max@example.com", password_hash="hashed-password")

    assert isinstance(user.id, UUID)
    assert user.email == "max@example.com"
    assert user.password_hash == "hashed-password"
    assert user.auth_provider == "local"
    assert user.is_active is True
    assert isinstance(user.created_at, datetime)
    assert isinstance(user.updated_at, datetime)
    assert user.created_at.tzinfo == UTC
    assert user.updated_at.tzinfo == UTC


def test_user_profile_defaults_match_mvp_profile_shape():
    user = User(email="max@example.com", password_hash="hashed-password")
    profile = UserProfile(user_id=user.id, target_goal="side_project")

    assert isinstance(profile.id, UUID)
    assert profile.user_id == user.id
    assert profile.interests == []
    assert profile.skills == []
    assert profile.target_goal == "side_project"
    assert profile.market_preference == "any"
    assert profile.complexity_preference == "medium"
    assert profile.monetization_preference == "unknown"
    assert profile.excluded_markets == []
    assert profile.preferred_language == "de"
    assert isinstance(profile.created_at, datetime)
    assert isinstance(profile.updated_at, datetime)


def test_user_profile_list_defaults_are_not_shared_between_instances():
    first = UserProfile(target_goal="side_project")
    second = UserProfile(target_goal="startup")

    first.interests.append("ai")
    first.skills.append("android")
    first.excluded_markets.append("gambling")

    assert second.interests == []
    assert second.skills == []
    assert second.excluded_markets == []


def test_user_profile_table_name_is_user_profiles():
    assert UserProfile.__tablename__ == "user_profiles"
