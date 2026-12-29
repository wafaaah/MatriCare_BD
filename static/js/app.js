document.addEventListener("DOMContentLoaded", function () {
    // MOBILE SIDEBAR
    const menuButton = document.getElementById("mobileMenuButton");
    const sidebar = document.getElementById("dashboardSidebar");
    const overlay = document.getElementById("sidebarOverlay");

    if (menuButton && sidebar && overlay) {
        function closeSidebar() {
            sidebar.classList.remove("open");
            overlay.classList.remove("show");
            document.body.classList.remove("sidebar-open");
            menuButton.setAttribute("aria-expanded", "false");
        }

        function toggleSidebar() {
            const isOpen = !sidebar.classList.contains("open");

            sidebar.classList.toggle("open", isOpen);
            overlay.classList.toggle("show", isOpen);
            document.body.classList.toggle("sidebar-open", isOpen);
            menuButton.setAttribute("aria-expanded", String(isOpen));
        }

        closeSidebar();

        menuButton.addEventListener("click", toggleSidebar);
        overlay.addEventListener("click", closeSidebar);

        sidebar.addEventListener("click", function (event) {
            const link = event.target.closest("a");
            if (link && sidebar.contains(link)) closeSidebar();
        }, true);

        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape") {
                closeSidebar();
            }
        });

        window.addEventListener("resize", function () {
            if (window.innerWidth > 900) {
                closeSidebar();
            }
        });
    }

    // SEARCH AND FILTER RECENT ACTIVITY
    const searchInput = document.getElementById("dashboardSearch");
    const clearSearchButton = document.getElementById("clearDashboardSearch");
    const activityRows = document.querySelectorAll("[data-activity-row]");
    const activityFilter = document.getElementById("activityFilter");
    const noResults = document.getElementById("activityNoResults");
    const resultCount = document.getElementById("activityResultCount");

    function normalizeText(value) {
        return value
            .toLocaleLowerCase()
            .normalize("NFKD")
            .replace(/[\u0300-\u036f]/g, "")
            .trim();
    }

    function filterActivity() {
        const searchText = searchInput
            ? normalizeText(searchInput.value)
            : "";

        const selectedCategory = activityFilter
            ? activityFilter.value
            : "all";

        let visibleCount = 0;

        activityRows.forEach(function (row) {
            const rowText = normalizeText(row.textContent);
            const category = row.dataset.category || "";

            const matchesSearch = rowText.includes(searchText);
            const matchesCategory =
                selectedCategory === "all" ||
                category === selectedCategory;

            const isVisible = matchesSearch && matchesCategory;
            row.hidden = !isVisible;

            if (isVisible) {
                visibleCount += 1;
            }
        });

        if (noResults) {
            noResults.hidden = visibleCount !== 0;
        }

        if (resultCount) {
            resultCount.textContent =
                visibleCount === 1
                    ? "1 result"
                    : `${visibleCount} results`;
        }

        if (clearSearchButton && searchInput) {
            clearSearchButton.hidden = searchInput.value.length === 0;
        }
    }

    if (searchInput) {
        searchInput.addEventListener("input", filterActivity);

        searchInput.addEventListener("keydown", function (event) {
            if (event.key === "Escape") {
                searchInput.value = "";
                filterActivity();
            }
        });
    }

    if (clearSearchButton && searchInput) {
        clearSearchButton.addEventListener("click", function () {
            searchInput.value = "";
            searchInput.focus();
            filterActivity();
        });
    }

    if (activityFilter) {
        activityFilter.addEventListener("change", filterActivity);
    }

    document.addEventListener("keydown", function (event) {
        const activeTag = document.activeElement
            ? document.activeElement.tagName
            : "";

        if (
            event.key === "/" &&
            activeTag !== "INPUT" &&
            activeTag !== "TEXTAREA" &&
            searchInput
        ) {
            event.preventDefault();
            searchInput.focus();
        }
    });

    filterActivity();

    // CHART BAR WIDTH
    const chartRows = document.querySelectorAll(".chart-row");
    let largestValue = 0;

    chartRows.forEach(function (row) {
        const valueElement = row.querySelector("strong");
        const value = valueElement ? Number(valueElement.textContent) : 0;

        if (value > largestValue) {
            largestValue = value;
        }
    });

    chartRows.forEach(function (row) {
        const valueElement = row.querySelector("strong");
        const bar = row.querySelector(".chart-fill");
        const value = valueElement ? Number(valueElement.textContent) : 0;

        if (bar && largestValue > 0) {
            bar.style.width = `${(value / largestValue) * 100}%`;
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
});