# Publishing Tech Savvy AI Car Advisor

The site has two parts:

| Part | Files | Where it runs |
|---|---|---|
| The advisor (the search tool) | `app.py`, `main.py`, `requirements.txt`, `.streamlit/config.toml` | Streamlit Community Cloud |
| The public website (home, how it works, about, contact, advisor, privacy, terms) | `website/` folder | Netlify (drag and drop) or GitHub Pages |

Nothing here is published yet. Work through the checklist first.

## Before you publish

1. **Rotate every key that was pasted into chat.** Create new Gemini and Tavily keys and revoke the old ones. Only the new keys go into the hosting settings in step 2.
2. **Check billing.** The Gemini and Tavily usage is billed to your accounts. Free tiers have limits, and public visitors can use them up quickly. Set spending limits where the provider offers them, and watch usage after launch.
3. **Set the public app address.** After step 2 gives you an address such as `https://your-app-name.streamlit.app`, open `website/site.js`, find the line `var APP_URL = ...` near the top, and replace the address inside the quotes. The website's advisor page and the "Open in a new tab" links use that one setting. Also make the app public in Streamlit (the app's Share settings), or visitors will be sent to a Streamlit sign-in page.
4. **Check the contact details.** Confirm the contact email and the governing jurisdiction shown on `website/privacy.html` and `website/terms.html`.
5. **Get the legal pages reviewed.** The privacy notice and terms are drafts. Have a qualified adviser check them before launch.

## Step 1: Put the code on GitHub

1. Create a GitHub account if you do not have one, then create a new repository. A private repository works with Streamlit Community Cloud.
2. Upload the project. The `.gitignore` file keeps `.env`, `.venv/` and `.streamlit/secrets.toml` out of GitHub, so your keys are not uploaded.

If you use git, run this from the project folder:

```powershell
git init
git add .
git commit -m "Tech Savvy AI Car Advisor"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

Before the last command, check with `git status` that no `.env` file is listed.

## Step 2: Deploy the advisor (Streamlit Community Cloud)

1. Go to share.streamlit.io and sign in with GitHub.
2. Choose **Create app**, then select your repository, the `main` branch, and `app.py` as the main file.
3. Open **Advanced settings** and paste these into **Secrets**, using your new keys:

```toml
GEMINI_API_KEY = "your-new-gemini-key"
TAVILY_API_KEY = "your-new-tavily-key"
```

4. Choose **Deploy**. The first start takes a few minutes while the packages install. If the install fails, copy the error message and send it to me.

## Step 3: Deploy the website (Netlify)

1. Go to netlify.com and open the drop page (Netlify Drop).
2. Drag the `website` folder onto the page. You get a public address.
3. To update a live site later, open the site in Netlify, go to **Deploys**, and drag the `website` folder onto the box there.
4. The contact form uses Netlify Forms. In the site's **Forms** settings, add an email notification so messages reach you.
5. Optional: connect your own domain name in the Netlify site settings.

## Test before you share

- Open the website, change a few choices in **Build your brief**, and click **Open in the advisor**. Check that the advisor page opens inside the site with your choices filled in, then click **Get my recommendations**.
- Send a test message from the contact page and check that it appears under **Forms** in Netlify.
- Open the privacy notice and the terms from the footer.
- Try the search on a phone as well as a computer.

## How the website shows the advisor

The website's **advisor** page shows the app inside the site, using the app's direct address (`https://your-app-name.streamlit.app/~/+/`). Streamlit's normal page for an app cannot be shown inside another website, so the direct address is used instead. Visitors who prefer, or whose browser has trouble, can use **Open in a new tab**, which uses the normal address.

- If Streamlit ever changes that direct address, the frame will stop working. Update the line that builds `frame.src` in `website/site.js`.
- Apps on Streamlit Community Cloud can go to sleep when nobody has used them for a while. The first visit afterwards can be slow, or the frame can stay blank. If so, open the app once in a new tab to wake it.

## Limits to know

- **Searches per visit:** `MAX_SEARCHES_PER_VISIT` in `app.py` (default 5). The count is per browser session, so reloading the page starts a new count. It is a basic guard, not a hard cap.
- **Repeat searches:** an identical brief reuses its answer for one hour, which saves quota.
- **Scale:** many visitors will need paid plans for the AI and search providers, and possibly a larger hosting plan.
