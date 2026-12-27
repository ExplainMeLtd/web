// A same-page jump leaves a native popover open over the destination.
const menu = document.getElementById("mobile-menu");
menu.addEventListener("click", (event) => {
  if (event.target.closest('a[href^="/#"]')) menu.hidePopover?.();
});
