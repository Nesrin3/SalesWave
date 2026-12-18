const ctx = document.getElementById("salesChart");

new Chart(ctx, {
    type: "line",

    data: {
        labels: ["May 24", "May 31", "June 7", "june 14", "June 21"],

        datasets: [{
            label: "Predicted Sales",
            data: [5918, 5922, 6100, 6300, 6500],
            borderColor: "#7565b5",
            backgroundColor: "rgba(117, 101, 181, 0.1)",
            tension: 0.4,
        }]
    }
});

const storeCtx = document.getElementById("storeChart");

new Chart(storeCtx, {
    type: "bar",

    data: {
        labels: ["Store 1", "Store 2", "Store 3", "Store 4", "Store 5"],

        datasets: [{
            label: "Predicted Sales",
            data: [15000, 22000, 18000, 27000, 20000],
            backgroundColor: "#b9afe0",
            borderRadius: 8
        }]
    }
});

const sidebar = document.getElementById("sidebar");
const toggleButton = document.getElementById("sidebarToggle");
const sidebarOverlay = document.getElementById("sidebarOverlay");


toggleButton.addEventListener("click", function() {

    if (window.innerWidth <= 768) {
        toggleButton.style.display = "none";
        sidebar.classList.toggle("mobile-open");
        sidebarOverlay.classList.toggle("active");
    } else {

        sidebar.classList.toggle("collapsed");

    }

});

sidebar.addEventListener("transitionend", function() {
    if (!sidebar.classList.contains("mobile-open")) {
        toggleButton.style.display = "block";
    }
})

sidebarOverlay.addEventListener("click", function() {
    sidebar.classList.remove("mobile-open");
    sidebarOverlay.classList.remove("active");
});


const pages = [
    { link: "dashboardLink", section: "dashboardSection"},
    { link: "salesPredictionLink", section: "salesPrediction"},
    { link: "analyticsLink", section: "analyticsSection"},
    { link: "storesLink", section: "storesSection"},
    { link: "historyLink", section: "historySection"},
    { link: "settingsLink", section: "settingsSection"}
];

function showPage(sectionId, linkId) {
    document.querySelectorAll(".page-section").forEach(function(section){
        section.classList.remove("active");
    });

    document.getElementById(sectionId).classList.add("active");

    document.querySelectorAll(".sidebar li").forEach(function(item){
        item.classList.remove("active");
    });

    document.getElementById(linkId).classList.add("active");
}

pages.forEach(function(page){
    document.getElementById(page.link).addEventListener("click", function(){
        showPage(page.section, page.link);
    });
});

const dashboardCtx = document.getElementById("dashboardSalesChart");

new Chart(dashboardCtx, {
    type: "line",

    data: {
        labels: ["May 24", "May 31", "June 7", "June 14", "June 21"],

        datasets: [{
            label: "Predicted Sales",
            data: [5918, 5922, 6100, 6300, 6500],

            borderColor: "#7565B5",
            backgroundColor: "rgba(117, 101, 181, 0.1)",
            fill: true,
            tension : 0.4
    }]
    },
    options: {
        responsive: true,
        maintainAspectRato: false
    }
});

const newPredictionBtn = document.getElementById("newPredictionBtn");
const viewAnalyticsBtn = document.getElementById("viewAnalyticsBtn");

newPredictionBtn.addEventListener("click", function(){
    showPage("salesPrediction", "salesPredictionLink");
});

viewAnalyticsBtn.addEventListener("click", function(){
    showPage("performanceSection", "analyticsLink");
    document.getElementById("analyticsSection").classList.add("active");
});
document.getElementById("analyticsLink").addEventListener("click", function(){
    showPage("performanceSection", "analyticsLink");
    document.getElementById("analyticsSection").classList.add("active");
});

const predictBtn = document.getElementById("predictionBtn");
predictBtn.addEventListener("click", function() {
    console.log("Predict button clicked!");
    const storeId = document.getElementById("storeId");
    const department = document.getElementById("department");
    const predictionDate = document.getElementById("predictionDate");

    console.log("Store:", storeId);
    console.log("Department:", department);
    console.log("Date:", predictionDate);

    if (!storeId.checkValidity()) {
    storeId.reportValidity();
    return;
    }

    if (!department.checkValidity()) {
    department.reportValidity();
    return;
    }

    if (!predictionDate.checkValidity()) {
    predictionDate.reportValidity();
    return;
    }

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            store_id: storeId.value,
            department: department.value,
            date: predictionDate.value
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log("Backend response;", data);

        if (data.error) {
            document.getElementById("predictionMessage").textContent = data.error;
            return;
        }

        document.getElementById("predictedSales").textContent = 
        "$" + data.predicted_sales.toFixed(2);

        document.getElementById("predictionMessage").textContent = 
        "Prediction completed successfully!";

        loadPredictionHistory();
    })
    .catch(error => {
        console.error("Error:", error);

        document.getElementById("predictionMessage").textContent = "Backend connection failed!";
    });

});

function loadPredictionHistory(){

    fetch("http://127.0.0.1:5000/history")
    .then(response => response.json())
    .then(data => {
        const tableBody = document.getElementById("historyTableBody");

        tableBody.innerHTML = "";
        data.forEach(item => {
            const row = document.createElement("tr");

            row.innerHTML = `
               <td>${item.store_id}</td>
               <td>${item.department}</td>
               <td>${item.date}</td>
               <td>${item.predicted_sales.toFixed(2)}</td>
            `;

            tableBody.appendChild(row);
        });

    })
    .catch(error => {
        console.error("History Error:", error);
    });
}

document.getElementById("historyLink"),addEventListener("click", function () {
    loadPredictionHistory();
});

function loadStores() {
    const tableBody = document.getElementById("storesTableBody");
    fetch("http://127.0.0.1:5000/stores")
    .then(response => response.json())
    .then(stores => {
        tableBody.innerHTML = "";

        stores.forEach(store => {
            const row = document.createElement("tr");

            row.innerHTML = `
               <td>${store.store_id}</td>
               <td>${store.type}</td>
               <td>${store.size}</td>
               <td>$${store.average_sales.toLocaleString("en-US", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
               })}</td>
            `;

            tableBody.appendChild(row);
        });
    })
    .catch(error => {
        console.error("Error loading stores:", error);
        container.innerHTML = '<tr><td colspan="4">Failed to load stores.</td></tr>';
    });
}
loadStores();

const themeSelect = document.getElementById("themeSelect");

themeSelect.addEventListener("change", function() {
    if(themeSelect.value === "dark") {
        document.body.classList.add("dark-mode");
    } else {
        document.body.classList.remove("dark-mode");
    }
});