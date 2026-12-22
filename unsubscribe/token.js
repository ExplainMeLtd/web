// Only an explicit press submits. Keep the token out of URLs sent to servers.
const token = location.hash.slice(1);
history.replaceState(null, "", location.pathname);
if (/^[A-Za-z0-9_-]{43}$/.test(token)) {
  document.getElementById("token").value = token;
  document.getElementById("confirm").disabled = false;
  document.getElementById("missing").hidden = true;
}
