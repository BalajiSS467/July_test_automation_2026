import os
import pytest

from July_test_automation_2026.page_object.web_ui_object import WebUiObject
from July_test_automation_2026.utilities.read_json import ReadJson
from July_test_automation_2026.utilities.customLogger import LogGen

data = ReadJson.get_test_data()

project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
screenshot_path = os.path.join(project_dir, "screenshots")


class TestWebFunction:

    logger = LogGen.loggen()

    @pytest.fixture(autouse=True)
    def class_setup(self, setup):
        self.driver = setup
        self.web_ui = WebUiObject(self.driver)

    def verify(self, actual, expected, screenshot_name):
        """
        Common verification method.
        Takes screenshot only if assertion fails.
        """
        try:
            assert actual == expected
            self.logger.info("Verification Passed")
        except AssertionError:
            self.logger.error("Verification Failed")
            self.driver.save_screenshot(
                os.path.join(screenshot_path, screenshot_name)
            )
            raise

    @pytest.mark.sanity
    def test_category_options(self):

        self.logger.info("***** test_category_options Started *****")

        actual = self.web_ui.get_category_options()

        self.verify(
            actual,
            data["category_options"],
            "test_category_options.png"
        )

    @pytest.mark.sanity
    def test_type_list(self):

        self.logger.info("***** test_type_list Started *****")

        actual = self.web_ui.get_type_list()

        self.verify(
            actual,
            data["type_list"],
            "test_type_list.png"
        )

    @pytest.mark.sanity
    def test_genre_list(self):

        self.logger.info("***** test_genre_list Started *****")

        movie, tv = self.web_ui.get_genre_list()

        self.verify(
            movie,
            data["movie_genres"],
            "movie_genres.png"
        )

        self.verify(
            tv,
            data["tv_show_genres"],
            "tv_show_genres.png"
        )

    @pytest.mark.regression
    def test_discoverOptions_filter(self):

        self.logger.info("***** test_discoverOptions_filter Started *****")

        filter_data = data["discover_filter"]

        self.web_ui.select_type(filter_data["type"])
        self.web_ui.select_genre(*filter_data["genres"])
        self.web_ui.select_start_year(filter_data["start_year"])
        self.web_ui.select_end_year(filter_data["end_year"])
        self.web_ui.click_rating_star(filter_data["rating"])

        actual = self.web_ui.filtered_movie_result()

        self.verify(
            actual,
            filter_data["expected_movie_count"],
            "test_discoverOptions_filter.png"
        )