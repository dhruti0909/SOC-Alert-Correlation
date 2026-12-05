
document.addEventListener("DOMContentLoaded", function () {

    // =================================
    // REAL SECURITY ALERT TRENDS
    // =================================

    const trendCanvas = document.getElementById("alertTrendChart");

    if (trendCanvas) {

        const trendData = window.socTrendData || {
            labels: [],
            critical: [],
            high: [],
            medium: [],
            low: []
        };

        new Chart(trendCanvas, {
            type: "line",

            data: {
                labels: trendData.labels,

                datasets: [
                    {
                        label: "Critical",
                        data: trendData.critical,
                        borderColor: "#f15b6c",
                        backgroundColor: "#f15b6c22",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 2
                    },
                    {
                        label: "High",
                        data: trendData.high,
                        borderColor: "#f5a641",
                        backgroundColor: "#f5a64122",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 2
                    },
                    {
                        label: "Medium",
                        data: trendData.medium,
                        borderColor: "#3985f7",
                        backgroundColor: "#3985f722",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 2
                    },
                    {
                        label: "Low",
                        data: trendData.low,
                        borderColor: "#25c58b",
                        backgroundColor: "#25c58b22",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 2
                    }
                ]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        labels: {
                            color: "#b5c5da",
                            usePointStyle: true,
                            padding: 18
                        }
                    }
                },

                scales: {
                    x: {
                        ticks: {
                            color: "#91a2ba"
                        },
                        grid: {
                            color: "#263851"
                        }
                    },

                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0,
                            color: "#91a2ba"
                        },
                        grid: {
                            color: "#263851"
                        }
                    }
                }
            }
        });
    }


    // =================================
    // REAL DATABASE RISK DISTRIBUTION
    // =================================

    const riskCanvas = document.getElementById("riskDistributionChart");

    if (riskCanvas) {

        const riskData = window.socRiskData || {
            critical: 0,
            high: 0,
            medium: 0,
            low: 0
        };

        new Chart(riskCanvas, {
            type: "doughnut",

            data: {
                labels: ["Critical", "High", "Medium", "Low"],

                datasets: [{
                    data: [
                        riskData.critical,
                        riskData.high,
                        riskData.medium,
                        riskData.low
                    ],

                    backgroundColor: [
                        "#f15b6c",
                        "#f5a641",
                        "#3985f7",
                        "#25c58b"
                    ],

                    borderColor: "#111e32",
                    borderWidth: 4,
                    hoverOffset: 8
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: "70%",

                plugins: {
                    legend: {
                        position: "bottom",

                        labels: {
                            color: "#b5c5da",
                            padding: 17,
                            usePointStyle: true
                        }
                    }
                }
            }
        });
    }

});
