# wezer

Getting weather data with GitHub Actions.

Every two hours, a scheduled GitHub Actions workflow fetches the current temperature and conditions for Tbilisi from the OpenWeatherMap API and appends them to `weather_data.csv`. The same run regenerates `index.html`, an interactive Plotly chart of the collected temperatures, and commits both files back to the repository.

Once that workflow succeeds, a second workflow publishes the page to GitHub Pages at [lperto.github.io/wezer](https://lperto.github.io/wezer/). The chart opens on the most recent three months of readings, and you can pan or zoom out to see the full history going back to January 2024.
