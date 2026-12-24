# TechGym Speakers Hub

Open CFPs, conference trackers and talk prep links, kept by the TechGym speakers community.

**Site:** https://anatshk.github.io/techgym-speakers-hub/

## Add content

Add a CFP to the table if you'd recommend it to other TechGym speakers. No need to copy everything from the conference trackers. If you find a good new tracker, add it to [`_data/cfp_aggregators.yml`](_data/cfp_aggregators.yml).

You can do this in the browser, without cloning anything.

1. Open the right file and click the pencil icon:
   - [`_data/cfps.yml`](_data/cfps.yml) for an open CFP
   - [`_data/thoughts.yml`](_data/thoughts.yml) for a short snippet in "Thoughts from the group"
   - [`_data/cfp_aggregators.yml`](_data/cfp_aggregators.yml) for a site that tracks many CFPs
   - [`_data/talk_prep.yml`](_data/talk_prep.yml) for a talk prep guide, tool or template
2. Copy an existing entry and change it. Keep the indentation.
3. Click **Commit changes**, then **Propose changes**, and open the pull request.

An automatic check tells you if something in the file needs fixing. The site updates a minute or two after the pull request is merged.

A CFP looks like this:

```yaml
- name: Example Conf 2027
  url: https://example.com/cfp
  domain: General tech
  event_date: 2027-05-12
  event_end: 2027-05-13
  location: Tel Aviv
  deadline: 2027-01-31
  note: Backend and data talks, in English.
```

`name`, `url` and `domain` are required. Leave out `event_end` for a one-day event. If you don't know the deadline, leave it empty and the page will say "Not listed". Add your entry anywhere in the list: the page sorts by deadline, then by event date, nearest first. CFPs stay open through their deadline day (Israel time), then move to "Closed" by themselves. The same happens the day after the event starts, even if no deadline is listed.

If a value contains a colon followed by a space, put it in quotes: `note: "Topics: data, AI"`.

## Run it locally

Needs Ruby.

```sh
bundle install
PAGES_REPO_NWO=owner/repo bundle exec jekyll serve
```

## Publishing

GitHub Pages builds the site from the `main` branch: **Settings > Pages > Deploy from a branch > main, / (root)**.
