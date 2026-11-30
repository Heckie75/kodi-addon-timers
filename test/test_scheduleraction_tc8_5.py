import unittest
from datetime import datetime

from resources.lib.test.mockplayer import VIDEO
from resources.lib.test.mockstorage import MockStorage
from resources.lib.timer.timer import (END_TYPE_TIME, FADE_OFF,
                                       MEDIA_ACTION_START_STOP, TIMER_BY_DATE)


class TestSchedulerActions_8_5(unittest.TestCase):

    def _assert_midnight_conversion(self, base, expected_date):
        data = [
            {
                "date": "",
                "days": [3],
                "duration": "01:00",
                "duration_offset": 0,
                "end": "00:15",
                "end_offset": 0,
                "end_type": END_TYPE_TIME,
                "fade": FADE_OFF,
                "id": 1,
                "label": "Timer 1",
                "media_action": MEDIA_ACTION_START_STOP,
                "media_type": VIDEO,
                "notify": True,
                "path": "videodb://1/1/1.mp3",
                "priority": 0,
                "repeat": False,
                "resume": True,
                "shuffle": False,
                "start": "23:15",
                "start_offset": 0,
                "system_action": 0,
                "vol_max": 100,
                "vol_min": 80
            }
        ]

        timer = MockStorage(data=data).load_timers_from_storage()[0]

        self.assertTrue(timer.to_timer_by_date(base))
        self.assertEqual(timer.date, expected_date)
        self.assertEqual(timer.days, [TIMER_BY_DATE])

    def test_tc_8_5_1(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu 23:14  just before start
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 15, 23, 14), "2024-08-15")

    def test_tc_8_5_2(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu 23:15  exactly at start
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 15, 23, 15), "2024-08-15")

    def test_tc_8_5_3(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu 23:30  inside period
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 15, 23, 30), "2024-08-15")

    def test_tc_8_5_4(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu       Friday 00:14
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 16, 0, 14), "2024-08-15")

    def test_tc_8_5_5(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu       Friday 00:15
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 16, 0, 15), "2024-08-22")

    def test_tc_8_5_6(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu       Friday 00:16
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 16, 0, 16), "2024-08-22")

    def test_tc_8_5_7(self):
        """
        Timer 1      S----X                     (23:15 - 00:15)

        t       |----|----|----|----|
                Thu 12:00 outside period
        """

        self._assert_midnight_conversion(
            datetime(2024, 8, 15, 12, 0), "2024-08-15")
