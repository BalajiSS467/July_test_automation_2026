from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WebUiObject:

    Category_options_xpath = "//ul[@class='list-none flex']/li/a"

    type_drp_xpath = "//p[text()='Type']/following-sibling::div"
    type_options_xpath = "//*[starts-with(@id,'react-select-2-option')]"

    genre_drp_xpath = "//p[text()='Genre']/following-sibling::div"
    genre_options_xpath = "//p[.='Genre']/following::div[contains(@class,'option')]"

    start_year_drp_xpath = "(//p[text()='Year']/following::div[contains(@class,'container')])[1]"
    end_year_drp_xpath = "(//p[text()='Year']/following::div[contains(@class,'container')])[2]"

    filter_movie_list = "//div[@class='flex flex-col items-center']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, xpath):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        ).click()

    def get_category_options(self):
        return [
            element.text
            for element in self.driver.find_elements(By.XPATH, self.Category_options_xpath)
        ]

    def get_type_list(self):

        self.click(self.type_drp_xpath)

        options = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, self.type_options_xpath)
            )
        )

        return [option.text for option in options]

    def get_genre_list(self):

        self.select_type("Movie")
        movie = self.fetch_genres()

        self.select_type("TV Shows")
        tv = self.fetch_genres()

        return movie, tv

    def fetch_genres(self):

        self.click(self.genre_drp_xpath)

        options = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, self.genre_options_xpath)
            )
        )

        genres = [option.text for option in options]

        self.click(self.genre_drp_xpath)

        return genres

    def select_type(self, movie_type):

        self.click(self.type_drp_xpath)

        self.click(
            f"//div[normalize-space()='{movie_type}']"
        )

    def select_genre(self, *genres):

        for genre in genres:

            self.click(self.genre_drp_xpath)

            self.click(
                f"//div[contains(@id,'react-select-3-option') and normalize-space()='{genre}']"
            )

    def select_start_year(self, year):

        self.click(self.start_year_drp_xpath)

        self.click(
            f"//div[normalize-space()='{year}']"
        )

    def select_end_year(self, year):

        self.click(self.end_year_drp_xpath)

        self.click(
            f"//div[normalize-space()='{year}']"
        )

    def click_rating_star(self, rating):

        self.click(
            f"(//ul[contains(@class,'rc-rate')]/li)[{rating}]"
        )

    def filtered_movie_result(self):

        movies = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, self.filter_movie_list)
            )
        )

        return len(movies)