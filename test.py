import unittest

from weather import Weather


class TestWeatherProgram(unittest.TestCase):
    # Unit tests for the three weather data methods using mocked API data.

    # Set up test fixtures before each test method
    def setUp(self):
        # Create a test Weather instance
        self.test_weather = Weather(
            latitude=42.4904,
            longitude=-83.013,
            month=11,
            day=4,
            year=2025
        )

    # Test 1: Tests that temperature statistics are calculated correctly
    def test_get_mean_temp(self):
        # Mock the _get_temp_data method to return known temperature values
        self.test_weather._get_temp_data = lambda x: [60.0, 65.0, 70.0, 55.0, 68.0]

        # Call the method being tested
        self.test_weather.get_mean_temp()

        # Verify calculations are correct
        # Expected: avg = (60+65+70+55+68)/5 = 63.6
        # Expected: min = 55.0
        # Expected: max = 70.0
        self.assertAlmostEqual(self.test_weather.avg_temp, 63.6)
        self.assertEqual(self.test_weather.min_temp, 55.0)
        self.assertEqual(self.test_weather.max_temp, 70.0)

        print("✓ Test 1 passed: get_mean_temp() calculations are correct")

    # Test 2: Tests that wind speed statistics are calculated correctly
    def test_get_max_wind_speed(self):
        # Mock the _get_temp_data method to return known wind speed values
        self.test_weather._get_temp_data = lambda x: [10.5, 15.2, 12.8, 9.3, 14.1]

        # Call the method being tested
        self.test_weather.get_max_wind_speed()

        # Verify calculations are correct
        # Expected: avg = (10.5+15.2+12.8+9.3+14.1)/5 = 12.38
        # Expected: min = 9.3
        # Expected: max = 15.2
        self.assertAlmostEqual(self.test_weather.avg_wind_speed, 12.38)
        self.assertEqual(self.test_weather.min_wind_speed, 9.3)
        self.assertEqual(self.test_weather.max_wind_speed, 15.2)

        print("✓ Test 2 passed: get_max_wind_speed() calculations are correct")

    # Test 3: Tests that precipitation statistics are calculated correctly
    def test_get_sum_precip(self):
        # Mock the _get_temp_data method to return known precipitation values
        self.test_weather._get_temp_data = lambda x: [0.5, 1.2, 0.8, 0.0, 1.0]

        # Call the method being tested
        self.test_weather.get_sum_precip()

        # Verify calculations are correct
        # Expected: sum = 0.5+1.2+0.8+0.0+1.0 = 3.5
        # Expected: min = 0.0
        # Expected: max = 1.2
        self.assertAlmostEqual(self.test_weather.sum_precip, 3.5)
        self.assertEqual(self.test_weather.min_precip, 0.0)
        self.assertEqual(self.test_weather.max_precip, 1.2)

        print("✓ Test 3 passed: get_sum_precip() calculations are correct")


if __name__ == '__main__':
    # Run the tests with verbose output
    unittest.main(verbosity=2)
