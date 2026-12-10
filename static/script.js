
document.addEventListener("DOMContentLoaded", function () {

    // Find the sentiment chart
    const chartCanvas = document.getElementById("sentimentChart");

    // Only initialize if the chart exists
    if (!chartCanvas) {
        return;
    }

    // Read sentiment data passed from Flask
    const sentimentLabels = JSON.parse(chartCanvas.dataset.labels);
    const sentimentValues = JSON.parse(chartCanvas.dataset.values);

    // Create the doughnut chart
    new Chart(chartCanvas, {
        type: "doughnut",

        data: {
            labels: sentimentLabels,
            datasets: [{
                data: sentimentValues,
                backgroundColor: [
                    "#22C55E",
                    "#EF4444",
                    "#94A3B8",
                    "#8B5CF6"
                ],
                borderColor: "#172238",
                borderWidth: 4,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: "68%",

            plugins: {
                legend: {
                    position: "bottom",
                    labels: {
                        color: "#F8FAFC",
                        padding: 20,
                        usePointStyle: true
                    }
                }
            }
        }
    });

});



document.addEventListener("DOMContentLoaded", function () {

    const sentimentFilter = document.getElementById("sentimentFilter");
    const reviewSearch = document.getElementById("reviewSearch");
    const reviewRows = document.querySelectorAll(".reviews-table tbody tr");
    const reviewCount = document.getElementById("reviewCount");

    if (!sentimentFilter || !reviewSearch || !reviewCount) {
        return;
    }

    function filterReviews() {

        const selectedSentiment = sentimentFilter.value.toLowerCase();
        const searchTerm = reviewSearch.value.toLowerCase().trim();

        let visibleCount = 0;

        reviewRows.forEach(function (row) {

            const sentimentBadge = row.querySelector(".sentiment-badge");

            const rowSentiment = sentimentBadge
                ? sentimentBadge.textContent.trim().toLowerCase()
                : "";

            // Search the customer review and AI explanation
            const rowText = row.textContent.toLowerCase();

            const matchesSentiment =
                selectedSentiment === "all" ||
                rowSentiment === selectedSentiment;

            const matchesSearch =
                searchTerm === "" ||
                rowText.includes(searchTerm);

            const shouldDisplay = matchesSentiment && matchesSearch;

            row.style.display = shouldDisplay ? "" : "none";

            if (shouldDisplay) {
                visibleCount++;
            }
        });

        reviewCount.textContent =
            `Showing ${visibleCount} of ${reviewRows.length} reviews`;
    }

    sentimentFilter.addEventListener("change", filterReviews);
    reviewSearch.addEventListener("input", filterReviews);

    filterReviews();

});

// Loading screen when submitting a CSV file

document.addEventListener("DOMContentLoaded", function () {

    const uploadForm = document.querySelector(".upload-form");
    const loadingOverlay = document.getElementById("loadingOverlay");

    if (!uploadForm || !loadingOverlay) {
        return;
    }

    uploadForm.addEventListener("submit", function () {

        // Show the loading screen
        loadingOverlay.hidden = false;

        // Prevent repeated submissions
        const submitButton = uploadForm.querySelector(
            'button[type="submit"]'
        );

        if (submitButton) {
            submitButton.disabled = true;
            submitButton.textContent = "Analyzing Reviews...";
        }

    });

});

