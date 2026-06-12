"""
Test suite — verifies each bug fails as expected, and each fix passes.
Run with: python -m pytest tests/test_bugs.py -v
"""

import os
import sys
import pytest
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import bugs
import fixed


class TestIsValidUser:
    def test_requires_both_active_and_verified(self):
        assert bugs.is_valid_user(True, True) == True
        assert bugs.is_valid_user(True, False) == False
        assert bugs.is_valid_user(False, True) == False
        assert bugs.is_valid_user(False, False) == False

    def test_fix_requires_both(self):
        assert fixed.is_valid_user(True, True) == True
        assert fixed.is_valid_user(True, False) == False
        assert fixed.is_valid_user(False, True) == False
        assert fixed.is_valid_user(False, False) == False


class TestIsAdmin:
    def test_bug_inverted(self):
        assert bugs.is_admin("admin") == False   # should be True

    def test_fix_correct(self):
        assert fixed.is_admin("admin") == True
        assert fixed.is_admin("viewer") == False


class TestGetLastItem:
    def test_bug_returns_first(self):
        assert bugs.get_last_item([1, 2, 3, 4, 5]) == 1   # should be 5

    def test_fix_returns_last(self):
        assert fixed.get_last_item([1, 2, 3, 4, 5]) == 5
        assert fixed.get_last_item(["a", "b", "c"]) == "c"


class TestGetFullName:
    def test_bug_wrong_order(self):
        assert bugs.get_full_name("John", "Doe") == "John, Doe"   # should be Doe, John

    def test_fix_correct_order(self):
        assert fixed.get_full_name("John", "Doe") == "Doe, John"


class TestCalculateDiscount:
    def test_bug_wrong_formula(self):
        assert bugs.calculate_discount(100, 10) != 90.0   # gives 99.9

    def test_fix_correct(self):
        assert fixed.calculate_discount(100, 10) == 90.0
        assert fixed.calculate_discount(200, 25) == 150.0


class TestGetUniqueItems:
    def test_bug_mutates_input(self):
        original = [3, 1, 2, 1, 3]
        copy = original.copy()
        bugs.get_unique_items(original)
        assert original != copy   # input was sorted in place

    def test_fix_no_mutation(self):
        original = [3, 1, 2, 1, 3]
        copy = original.copy()
        fixed.get_unique_items(original)
        assert original == copy


class TestFindMax:
    def test_bug_missing_return(self):
        assert bugs.find_max([3, 1, 4, 1, 5, 9]) is None

    def test_fix_returns_max(self):
        assert fixed.find_max([3, 1, 4, 1, 5, 9]) == 9


class TestGetUsername:
    def test_bug_wrong_key(self):
        with pytest.raises(KeyError):
            bugs.get_username({"username": "mansi17"})

    def test_fix_correct_key(self):
        assert fixed.get_username({"username": "mansi17"}) == "mansi17"


class TestParseTemperature:
    def test_bug_int_drops_decimal(self):
        with pytest.raises(ValueError):
            bugs.parse_temperature("98.6")

    def test_fix_preserves_decimal(self):
        assert fixed.parse_temperature("98.6") == 98.6
        assert fixed.parse_temperature("-5.5") == -5.5


class TestNormalizeUsername:
    def test_bug_missing_strip(self):
        assert bugs.normalize_username("  Admin  ") == "  admin  "

    def test_fix_strip_and_lower(self):
        assert fixed.normalize_username("  Admin  ") == "admin"
        assert fixed.normalize_username("JOHN") == "john"


class TestEncodeMessage:
    def test_bug_returns_str(self):
        assert isinstance(bugs.encode_message("hello"), str)

    def test_fix_returns_bytes(self):
        assert isinstance(fixed.encode_message("hello"), bytes)
        assert fixed.encode_message("hello") == b"hello"


class TestGetConfigPath:
    def test_fix_uses_os_path_join(self):
        assert fixed.get_config_path("settings.json") == os.path.join("/etc/myapp", "settings.json")


class TestParseIntSafe:
    def test_bug_bare_except(self):
        assert bugs.parse_int_safe("abc") is None
        assert bugs.parse_int_safe("42") == 42

    def test_fix_handles_none_input(self):
        assert fixed.parse_int_safe("42") == 42
        assert fixed.parse_int_safe("abc") is None
        assert fixed.parse_int_safe(None) is None


class TestSafeDivide:
    def test_bug_wrong_exception_propagates(self):
        with pytest.raises(ZeroDivisionError):
            bugs.safe_divide(10, 0)

    def test_fix_returns_none(self):
        assert fixed.safe_divide(10, 0) is None
        assert fixed.safe_divide(10, 2) == 5.0


class TestGetTimeout:
    def test_bug_zero(self):
        assert bugs.get_timeout() == 0

    def test_fix_thirty(self):
        assert fixed.get_timeout() == 30


class TestGetActiveUsers:
    def test_bug_returns_none(self):
        assert bugs.get_active_users([{"active": False}]) is None

    def test_fix_returns_empty_list(self):
        assert fixed.get_active_users([{"active": False}]) == []

    def test_fix_filters_correctly(self):
        users = [{"name": "Alice", "active": True}, {"name": "Bob", "active": False}]
        result = fixed.get_active_users(users)
        assert len(result) == 1
        assert result[0]["name"] == "Alice"


class TestAddTag:
    def test_bug_missing_return(self):
        result = bugs.add_tag(["python"], "django")
        assert result is None

    def test_fix_returns_list(self):
        result = fixed.add_tag(["python"], "django")
        assert result == ["python", "django"]


class TestCategorizeScore:
    def test_bug_none_below_70(self):
        assert bugs.categorize_score(65) is None

    def test_fix_all_grades(self):
        assert fixed.categorize_score(95) == 'A'
        assert fixed.categorize_score(85) == 'B'
        assert fixed.categorize_score(75) == 'C'
        assert fixed.categorize_score(65) == 'F'


class TestGetHttpStatusMessage:
    def test_bug_500_unknown(self):
        assert bugs.get_http_status_message(500) == "Unknown"

    def test_fix_500_correct(self):
        assert fixed.get_http_status_message(500) == "Internal Server Error"


class TestCreateUser:
    def test_bug_no_validation(self):
        result = bugs.create_user("", "test@example.com")
        assert result["name"] == ""   # no error raised

    def test_bug_role_not_defaulted(self):
        result = bugs.create_user("Alice", "alice@example.com")
        assert result["role"] is None   # should default to 'viewer'

    def test_fix_validates_name(self):
        with pytest.raises(ValueError):
            fixed.create_user("", "alice@example.com")

    def test_fix_validates_email(self):
        with pytest.raises(ValueError):
            fixed.create_user("Alice", "")

    def test_fix_defaults_role(self):
        result = fixed.create_user("Alice", "alice@example.com")
        assert result["role"] == "viewer"

    def test_fix_explicit_role(self):
        result = fixed.create_user("Alice", "alice@example.com", role="admin")
        assert result["role"] == "admin"
