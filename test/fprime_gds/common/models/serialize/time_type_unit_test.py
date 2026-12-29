import datetime
import unittest

from fprime_gds.common.models.serialize.time_type import TimeType
from fprime_gds.common.utils.config_manager import ConfigManager
from fprime_gds.flask.json import time_type

UTC = datetime.timezone.utc
# 1980-01-01T00:00:00Z as Unix time
EPOCH_1980 = 315532800
PROC_EPOCH = TimeType.EPOCH_CONSTANT_PREFIX + "TB_PROC_TIME"


class TimeTypeTestCases(unittest.TestCase):
    def setUp(self):
        self.t0 = TimeType(TimeType.TimeBase("TB_NONE"), 0, 0, 0)
        self.t1 = TimeType(TimeType.TimeBase("TB_NONE"), 0, 1, 0)
        self.t15 = TimeType(TimeType.TimeBase("TB_NONE"), 0, 1, 500000)

    def test_LessThan(self):
        assert self.t0 >= self.t0, "0 is not less than 0"
        assert self.t0 >= 0, "0 is not less than 0"
        assert self.t0 < self.t1, "0 is less than 1"
        assert self.t0 < 1, "0 is less than 1"
        assert self.t0 < self.t15, "0 is less than 1.5"
        assert self.t0 < 1.5, "0 is less than 1.5"

    def test_LessThanEqualTo(self):
        assert self.t0 <= self.t1, "0 is less than 1"
        assert self.t0 <= 1, "0 is less than 1"
        assert self.t0 <= self.t15, "0 is less than 1.5"
        assert self.t0 <= 1.5, "0 is less than 1.5"
        assert self.t0 <= self.t0, "0 is equal to 0"
        assert self.t0 <= 0, "0 is equal to 0"

    def test_EqualTo(self):
        assert self.t0 == self.t0, "0 is equal to 0"
        assert self.t0 == 0, "0 is equal to 0"
        assert self.t0 != self.t1, "0 is not equal to 1"
        assert self.t0 != 1, "0 is not equal to 1"
        assert self.t0 != self.t15, "0 is not equal to 1.5"
        assert self.t0 != 1.5, "0 is not equal to 1.5"
        assert self.t15 == 1.5, "1.5 is not equal to 1.5"

    def test_NotEqualTo(self):
        assert self.t0 == self.t0, "0 is not equal to 0"
        assert self.t0 == 0, "0 is not equal to 0"
        assert self.t0 != self.t1, "0 is equal to 1"
        assert self.t0 != 1, "0 is equal to 1"
        assert self.t0 != self.t15, "0 is equal to 1.5"
        assert self.t0 != 1.5, "0 is equal to 1.5"

    def test_GreaterThan(self):
        assert self.t15 > self.t0, "1.5 is greater than 0"
        assert self.t15 > 0, "1.5 is greater than 0"
        assert self.t15 > self.t1, "1.5 is greater than 1"
        assert self.t15 > 1, "1.5 is greater than 1"
        assert self.t15 <= self.t15, "1.5 is not greater than 1.5"
        assert self.t15 <= 1.5, "1.5 is not greater than 1.5"

    def test_GreaterThanEqualTo(self):
        assert self.t15 >= self.t0, "1.5 is greater than 0"
        assert self.t15 >= 0, "1.5 is greater than 0"
        assert self.t15 >= self.t1, "1.5 is greater than 1"
        assert self.t15 >= 1, "1.5 is greater than 1"
        assert self.t15 >= self.t15, "1.5 is equal to 1.5"
        assert self.t15 >= 1.5, "1.5 is equal to 1.5"

    def test_Add(self):
        # identity property of addition
        t1_1 = self.t1 + self.t0
        assert t1_1 == self.t1, "1 equals 1"
        assert t1_1 is not self.t1, "the two objects are not the same instance"
        # addition examples
        t5 = self.t1 + self.t1 + self.t1 + 2
        assert t5 == 5, "adding 3 timestamps of 1 and a literal 2 is equal to 5"
        t15_1 = self.t0 + 1.5
        assert t15_1 == self.t15, "adding 1.5 to a timestamps of 0 is equal to 1.5"
        t15_1 = 1.5 + self.t0
        assert t15_1 == self.t15, "adding 1.5 to a timestamps of 0 is equal to 1.5"

    def test_Subtract(self):
        # identity property of subtraction
        t1_1 = self.t1 - self.t0
        assert t1_1 == self.t1, "1 equals 1"
        assert t1_1 is not self.t1, "the two objects are not the same instance"
        # some subtraction examples
        t3 = self.t0 + 3
        t15_1 = t3 - 1.5
        assert self.t15 == t15_1, "subtracting 1.5 from three gives 1.5"
        t27 = t3 - 0.3
        assert t27 == 2.7, "subtracting .3 from 3 equals 2.7"
        t15_1 = 3 - self.t15
        assert self.t15 == t15_1, "subtracting 1.5 from three gives 1.5"

    def test_Multiply(self):
        # identity property of subtraction
        t1_1 = self.t1 * self.t1
        assert t1_1 == self.t1, "1 equals 1"
        assert t1_1 is not self.t1, "the two objects are not the same instance"
        # some multiplication examples
        t5 = self.t1 * 5
        assert t5 == 5, "5 times 1 is 5"
        t6 = self.t15 * 4
        assert t6 == 6, "1.5 times 4 is 6"
        t075 = 0.5 * self.t15
        assert t075 == 0.75, "1.5 times .5 is 0.75"

    def test_TrueDivide(self):
        # identity property of division
        t1_1 = self.t1 / self.t1
        assert t1_1 == self.t1, "1 equals 1"
        assert t1_1 is not self.t1, "the two objects are not the same instance"
        # some division examples
        t6 = self.t0 + 6
        t4 = t6 / 1.5
        assert t4 == 4, "dividing 6 by 1.5 is 4"
        t4 = 6 / self.t15
        assert t4 == 4, "dividing 6 by 1.5 is 4"

    def test_FloorDivide(self):
        # identity property of division
        t1_1 = self.t1 // self.t1
        assert t1_1 == self.t1, "1 equals 1"
        assert t1_1 is not self.t1, "the two objects are not the same instance"
        # some division examples
        t6 = self.t0 + 6
        t3 = t6 // 1.7
        assert t3 == 3, "dividing 6 by 1.7 with floor division is 3"
        t3 = 5.5 // self.t15
        assert t3 == 3, "dividing 5.5 by 1.5 with floor division is 3"


class TimeBaseEpochTestCases(unittest.TestCase):
    """Calendar time of a time base comes from its epoch"""

    def tearDown(self):
        # A constant without a value is an unknown constant
        ConfigManager().set_constant(PROC_EPOCH, None)

    @staticmethod
    def time(base):
        return TimeType(TimeType.TimeBase(base), 0, 86400, 250000)

    def test_unix_bases_count_from_1970(self):
        for base in ("TB_WORKSTATION_TIME", "TB_SC_TIME"):
            time = self.time(base)
            assert time.epoch == 0
            assert time.get_datetime(UTC) == datetime.datetime(1970, 1, 2, 0, 0, 0, 250000, tzinfo=UTC)

    def test_base_without_epoch_has_no_calendar_time(self):
        time = self.time("TB_PROC_TIME")
        assert time.epoch is None
        assert time.get_datetime(UTC) is None
        assert time.to_readable(UTC) == "TB_PROC_TIME: 86400.250000s, context=0"

    def test_configured_epoch_gives_calendar_time(self):
        ConfigManager().set_constant(PROC_EPOCH, EPOCH_1980)
        time = self.time("TB_PROC_TIME")
        assert time.epoch == EPOCH_1980
        assert time.timeBase.val == "TB_PROC_TIME", "the time keeps its time base"
        assert time.seconds == 86400, "the time keeps its seconds"
        assert time.get_datetime(UTC) == datetime.datetime(1980, 1, 2, 0, 0, 0, 250000, tzinfo=UTC)
        assert time.to_readable(UTC) == "1980-01-02T00:00:00.250000+00:00"

    def test_configured_epoch_overrides_unix_default(self):
        name = TimeType.EPOCH_CONSTANT_PREFIX + "TB_SC_TIME"
        ConfigManager().set_constant(name, EPOCH_1980)
        try:
            assert self.time("TB_SC_TIME").get_datetime(UTC).year == 1980
        finally:
            ConfigManager().set_constant(name, None)

    def test_epoch_before_1970(self):
        ConfigManager().set_constant(PROC_EPOCH, -86400)
        assert self.time("TB_PROC_TIME").get_datetime(UTC) == datetime.datetime(
            1970, 1, 1, 0, 0, 0, 250000, tzinfo=UTC
        )

    def test_set_datetime_counts_from_epoch(self):
        ConfigManager().set_constant(PROC_EPOCH, EPOCH_1980)
        local = datetime.datetime.fromtimestamp(EPOCH_1980 + 86400)
        time = TimeType()
        time.set_datetime(local, TimeType.TimeBase("TB_PROC_TIME"))
        assert time.seconds == 86400
        time.set_datetime(local, TimeType.TimeBase("TB_WORKSTATION_TIME"))
        assert time.seconds == EPOCH_1980 + 86400

    def test_json_carries_base_and_epoch(self):
        assert time_type(self.time("TB_PROC_TIME")) == {
            "base": 1, "epoch": None, "context": 0, "seconds": 86400, "microseconds": 250000
        }
        ConfigManager().set_constant(PROC_EPOCH, EPOCH_1980)
        assert time_type(self.time("TB_PROC_TIME"))["epoch"] == EPOCH_1980
        assert self.time("TB_PROC_TIME").to_jsonable()["epoch"] == EPOCH_1980
        assert time_type(self.time("TB_WORKSTATION_TIME"))["epoch"] == 0


if __name__ == "__main__":
    unittest.main()
