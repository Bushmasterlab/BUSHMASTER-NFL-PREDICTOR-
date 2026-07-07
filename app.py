from flask import Flask, render_template, request
from predictor import get_team_names, predict_game, dashboard_preview

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    teams = get_team_names()
    result = None
    error = None
    selected_home = "Buffalo Bills"
    selected_away = "Baltimore Ravens"
    selected_stats_season = "auto"

    if request.method == "POST":
        selected_home = request.form.get("home_team", selected_home)
        selected_away = request.form.get("away_team", selected_away)
        selected_stats_season = request.form.get("stats_season", "auto")

        try:
            if not selected_home or not selected_away:
                error = "Pick both teams."
            elif selected_home == selected_away:
                error = "Pick two different teams."
            else:
                result = predict_game(selected_home, selected_away, selected_stats_season)
        except Exception as exc:
            error = f"Prediction error: {exc}"

    if result is None:
        result = dashboard_preview(selected_home, selected_away, selected_stats_season)

    return render_template(
        "index.html",
        teams=teams,
        result=result,
        error=error,
        selected_home=selected_home,
        selected_away=selected_away,
        selected_stats_season=selected_stats_season,
    )

if __name__ == "__main__":
    app.run(debug=True)