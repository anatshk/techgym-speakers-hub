// Shows time left for each CFP and moves expired ones to "Closed".
// A CFP stays open through its deadline day, Israel time.
(function () {
  const today = Date.parse(
    new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Jerusalem", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date())
  );
  const open = document.getElementById("open");
  const closed = document.getElementById("closed");

  for (const item of open.querySelectorAll("[data-deadline]")) {
    const days = Math.round((Date.parse(item.dataset.deadline) - today) / 864e5);
    const left = item.querySelector(".left");
    if (days < 0) {
      left.textContent = "Closed";
      closed.querySelector("ul").prepend(item); // most recently closed first
    } else {
      left.textContent = days === 0 ? "Last day" : days === 1 ? "1 day left" : days + " days left";
      item.classList.toggle("soon", days <= 7);
    }
  }

  const count = closed.querySelectorAll("li").length;
  closed.hidden = count === 0;
  closed.querySelector("summary span").textContent = count;
  document.getElementById("none").hidden = open.querySelector("li") !== null;
})();
