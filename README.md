# Intel sustainability timeline

I built this page for the Global Career Accelerator web development course using the [Intel timeline starter](https://github.com/Career-Accelerator-Classroom/02-prj-intel-sustainability). It’s a student exercise. The figures are static examples from the project.

The timeline covers nine milestones from 1968 to 2024. On wide screens you can scroll across the cards or tab through their buttons. On a phone the cards stack vertically. Each summary stays visible without hovering. Press Enter to open a detail dialog and Escape to return to its button.

## Run locally

Open `index.html` in a browser. The page loads Bootstrap 5.3.2, Bootstrap Icons and Roboto from external sites, so use an internet connection for the full experience. There is no build step.

- `index.html` holds the timeline, carousel and sample form.
- `js/timeline-modals.js` generates the detail dialogs from a list of milestones.
- `js/main.js` handles dark mode, text direction and the newsletter demo. The form checks the email format locally and discards the value.

## Check the page

Try the dark mode button and navigate the timeline with a keyboard. The carousel waits for input. With reduced motion enabled, scrolling and hover effects should be instant. Changing the page language to Arabic should move the first timeline card to the right.

For an optional automated check of these interactions and small-screen layout, run the following from the project root using Python 3.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check_page.py
```
