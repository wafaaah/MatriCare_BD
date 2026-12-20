document.addEventListener("DOMContentLoaded", function () {

    // MOBILE SIDEBAR

    const menuButton = document.getElementById("mobileMenuButton");
    const sidebar = document.getElementById("dashboardSidebar");
    const overlay = document.getElementById("sidebarOverlay");

    if (menuButton && sidebar && overlay) {

        menuButton.addEventListener("click", function () {
            sidebar.classList.toggle("open");
            overlay.classList.toggle("show");
        });

        overlay.addEventListener("click", function () {
            sidebar.classList.remove("open");
            overlay.classList.remove("show");
        });
    }

    // SEARCH RECENT ACTIVITY

    const searchInput = document.getElementById("dashboardSearch");
    const activityRows = document.querySelectorAll("[data-activity-row]");
    const activityFilter = document.getElementById("activityFilter");
    const noResults = document.getElementById("activityNoResults");

    function filterActivity() {

        const searchText = searchInput
            ? searchInput.value.toLowerCase().trim()
            : "";

        const selectedCategory = activityFilter
            ? activityFilter.value
            : "all";

        let visibleCount = 0;

        activityRows.forEach(function (row) {

            const rowText = row.textContent.toLowerCase();
            const category = row.dataset.category;

            const matchesSearch = rowText.includes(searchText);

            const matchesCategory =
                selectedCategory === "all" ||
                category === selectedCategory;

            if (matchesSearch && matchesCategory) {
                row.style.display = "";
                visibleCount++;
            } else {
                row.style.display = "none";
            }
        });

        if (noResults) {
            noResults.hidden = visibleCount !== 0;
        }
    }

    if (searchInput) {
        searchInput.addEventListener("input", filterActivity);
    }

    if (activityFilter) {
        activityFilter.addEventListener("change", filterActivity);
    }

    // CHART BAR WIDTH

    const chartRows = document.querySelectorAll(".chart-row");
    let largestValue = 0;

    chartRows.forEach(function (row) {
        const value = Number(
            row.querySelector("strong").textContent
        );

        if (value > largestValue) {
            largestValue = value;
        }
    });

    chartRows.forEach(function (row) {

        const value = Number(
            row.querySelector("strong").textContent
        );

        const bar = row.querySelector(".chart-fill");

        if (bar && largestValue > 0) {
            const percentage = (value / largestValue) * 100;
            bar.style.width = percentage + "%";
        }
    });

    // COMPACT VIEW

    const compactButton = document.getElementById("compactToggle");
    const dashboardWrapper = document.querySelector(".dashboard-wrapper");

    if (compactButton && dashboardWrapper) {

        compactButton.addEventListener("click", function () {

            const isCompact =
                dashboardWrapper.classList.toggle("compact-view");

            compactButton.textContent = isCompact
                ? "Normal view"
                : "Compact view";

            compactButton.setAttribute(
                "aria-pressed",
                isCompact ? "true" : "false"
            );
        });
    }

    // INITIAL FILTER

    filterActivity();

});