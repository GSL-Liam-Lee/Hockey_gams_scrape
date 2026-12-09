from bs4 import BeautifulSoup
import bs4
import pandas
import requests
from team_season import TeamSeason
from urllib.parse import urljoin
url = "https://www.scrapethissite.com/pages/forms/"

response = requests.get(url, timeout=10)

response.raise_for_status()

soup = bs4.BeautifulSoup(response.text, "html.parser")


teams = []


page_links = soup.select("ul.pagination a[href]")
page_links = page_links[1:-1]
for page_link in page_links:
    href = page_link.get("href")
    full_url = urljoin(url, href)

    response = requests.get(full_url,timeout=10)
    response.raise_for_status()
    soup = bs4.BeautifulSoup(response.text,"html.parser")

    
    team_cards = soup.select("tr.team")


    for team in team_cards:
        name = team.select_one("td.name").get_text(strip=True)
        year = team.select_one("td.year").get_text(strip=True)
        wins = int(team.select_one("td.wins").get_text(strip=True))
        losses = int(team.select_one("td.losses").get_text(strip=True))
        ot_losses_text = team.select_one("td.ot-losses").get_text(strip=True)
        ot_losses =  int(ot_losses_text) if ot_losses_text else 0
        win_per = float(team.select_one("td.pct").get_text(strip=True))
        goals_for = int(team.select_one("td.gf").get_text(strip=True))
        goals_against = int(team.select_one("td.ga").get_text(strip=True))

        team = TeamSeason(name, year, wins, losses, ot_losses, win_per, goals_for, goals_against)
        teams.append(team)
team_dicts = []
for team in teams:
    team_dicts.append(team.to_dict())

df = pandas.DataFrame(team_dicts)
df.to_csv("hockey_team_statistics.csv", index=False)



winning_record_count = sum(team.has_winning_record() for team in teams)
most_wins = max(teams, key=lambda team: team.wins)
highest_win_percentage = max(teams, key=lambda team: team.win_percentage)
greatest_goal_differential = max(teams, key=lambda team: team.goal_differential())

print(f"Records collected: {len(teams)}")
print(f"Team-seasons with winning records: {winning_record_count}")
print(
    f"Most wins: {most_wins.team_name} ({most_wins.year}) - "
    f"{most_wins.wins} wins"
)
print(
    f"Highest win percentage: {highest_win_percentage.team_name} "
    f"({highest_win_percentage.year}) - {highest_win_percentage.win_percentage}"
)
print(
    f"Greatest goal differential: {greatest_goal_differential.team_name} "
    f"({greatest_goal_differential.year}) - "
    f"{greatest_goal_differential.goal_differential()}"
)
