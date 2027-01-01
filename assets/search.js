// Filters the list while you type. Every word must match the name, the description or the section.
const main = document.querySelector("main");
const first = document.getElementById("contents");
const box = document.createElement("div");
box.id = "search";
box.innerHTML = '<input type="search" placeholder="Search: mangrove, tide, carbon, Python..." aria-label="Search the list"><div id="found" role="status"></div>';
main.insertBefore(box, first);

const sections = [];
for (let node = first.nextElementSibling.nextElementSibling, now = null; node; node = node.nextElementSibling) {
  if (node.tagName === "H2") sections.push((now = { head: node, parts: [] }));
  else if (now) now.parts.push(node);
}
const lists = sections.filter((s) => s.parts.some((p) => p.tagName === "UL"));
const other = sections.filter((s) => !lists.includes(s));
const items = lists.flatMap((s) => s.parts.filter((p) => p.tagName === "UL").flatMap((ul) => [...ul.children].map((li) => ({ li, text: (s.head.textContent + " " + li.textContent).toLowerCase() }))));

const input = box.querySelector("input"), found = box.querySelector("#found");
function search() {
  const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
  let n = 0;
  for (const { li, text } of items) n += !(li.hidden = !words.every((w) => text.includes(w)));
  for (const s of lists) {
    let any = false, title = null;
    for (const p of s.parts) {
      if (p.tagName !== "UL") { title = p; continue; }
      p.hidden = [...p.children].every((li) => li.hidden);
      if (title) title.hidden = p.hidden;
      title = null;
      any ||= !p.hidden;
    }
    s.head.hidden = !any;
  }
  for (const s of other) for (const p of [s.head, ...s.parts]) p.hidden = words.length > 0;
  main.classList.toggle("searching", words.length > 0);
  found.textContent = words.length ? (n ? `${n} of ${items.length}` : "Nothing found") : `${items.length} links`;
}
input.addEventListener("input", search);
search();
