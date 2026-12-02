document$.subscribe(() => {
	document.querySelectorAll("span.autonumber").forEach((span, index) => {
		span.textContent = index + 1;
	});
});
