// Shows time left for each CFP and moves expired ones to "Closed".
// A CFP stays open through its deadline day, Israel time. It also closes the day
// after the event starts, which covers CFPs with no deadline listed.
(function () {
  const today = Date.parse(
    new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Jerusalem", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date())
  );
  const open = document.getElementById("open");
  const closed = document.getElementById("closed");

  const daysUntil = (date) => Math.round((Date.parse(date) - today) / 864e5);
  // ISO dates sort as text, so the earlier of the two is when the CFP closed.
  const closedOn = (item) => [item.dataset.deadline, item.dataset.event].filter(Boolean).sort()[0];
  const expired = [];

  for (const item of open.tBodies[0].rows) {
    const left = item.querySelector(".left");
    const { deadline, event } = item.dataset;
    if ((deadline && daysUntil(deadline) < 0) || (event && daysUntil(event) < 0)) {
      left.textContent = "Closed";
      expired.push(item);
    } else if (deadline) {
      const days = daysUntil(deadline);
      left.textContent = days === 0 ? "Last day" : days === 1 ? "1 day left" : days + " days left";
      item.classList.toggle("soon", days <= 7);
    }
  }

  expired.sort((a, b) => closedOn(b).localeCompare(closedOn(a))); // most recently closed first
  closed.querySelector("tbody").append(...expired);

  closed.hidden = expired.length === 0;
  closed.querySelector("summary span").textContent = expired.length;
  closed.querySelector("table").prepend(open.tHead.cloneNode(true));

  const empty = open.tBodies[0].rows.length === 0;
  open.hidden = empty;
  document.getElementById("none").hidden = !empty;
})();
