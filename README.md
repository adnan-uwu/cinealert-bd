# CineAlert BD

An unofficial fan-made website and email alert checker for **Avengers: Doomsday** listings on Star Cineplex Bangladesh.

## What it does

- Checks Star Cineplex's public Coming Soon and Showtimes pages on a GitHub Actions schedule (about every five minutes).
- Looks for the movie title in the page content returned to the checker.
- Sends one email when it detects the title, provided the Gmail settings below are configured.
- Records that the alert was sent so later runs do not repeatedly email.

## Important limitations

This is not affiliated with Star Cineplex and does not reserve tickets. GitHub scheduled workflows are not real-time and can be delayed. The checker uses ordinary HTTP page retrieval; if Star Cineplex changes its site or renders listings only in browser-side JavaScript, the checker may not see the listing. An alert is not a guarantee that tickets remain available. Always verify on the official Star Cineplex website.

## Set up email alerts

In this repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret name | Value |
| --- | --- |
| `GMAIL_ADDRESS` | The Gmail address that will send alerts |
| `GMAIL_APP_PASSWORD` | A Google App Password for that Gmail account |
| `ALERT_EMAIL` | The address that should receive alerts |

Do not put passwords in source files or share them in chat. Google App Passwords require an eligible Google Account with 2-Step Verification enabled; if the option is unavailable, use another supported email setup rather than your normal Gmail password.

## Test the workflow

1. Open the **Actions** tab.
2. Select **Check Star Cineplex tickets**.
3. Choose **Run workflow**.
4. Open the run and inspect the logs.
5. Confirm that the pages are successfully fetched. If the checker reports that the title was not found, it only means it was not found in the fetched page content.

## Publish the website

1. Open **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch **main** and folder **/(root)**.
4. Save and wait for GitHub Pages to publish.
5. Open the Pages URL shown in that section.

## Reset the one-time alert

To allow a future test alert, delete `.state/avengers-doomsday-alerted` from the repository and commit the deletion. Do this only when you intentionally want to reset the alert.

## Official links

- [Star Cineplex](https://starcineplex.com/)
- [Coming Soon](https://starcineplex.com/movies?status=coming-soon)
- [Showtimes](https://starcineplex.com/showtimes)
