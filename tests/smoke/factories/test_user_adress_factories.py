import re

import pytest
from faker import Faker

from tests.common import create_faker
from tests.factories import FrenchUserFactory, JapanAddressFactory

local_faker = create_faker(locale="ja_JP")

_JP_CODE = re.compile(r"0[1-9]|[1-3][0-9]|4[0-7]")


class TestAddressFactory:

    @pytest.mark.current
    def test_faker_jp_state(self):
        abbr = local_faker.jp_state_abbr()
        assert _JP_CODE.fullmatch(abbr) is not None

    @pytest.mark.current
    def test_japan_state(self):
        address = JapanAddressFactory.build()
        assert address.country_code == "JP"


class TestUserFactories:

    @pytest.mark.current
    def test_french_user(self):
        user = FrenchUserFactory.build()
        assert user.address.country_code == "FR"


