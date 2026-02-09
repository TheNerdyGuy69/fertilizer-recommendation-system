document.getElementById("fertilizerForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const resultDiv = document.getElementById("result");
    const fertilizerNameEl = document.getElementById("fertilizerName");
    const videoSection = document.getElementById("videoSection");

    // 🔁 CLEAR OLD RESULT FIRST (VERY IMPORTANT)
    fertilizerNameEl.innerText = "Loading...";
    videoSection.innerHTML = "<p>Fetching updated recommendation...</p>";
    resultDiv.classList.remove("hidden");

    const data = {
        District_Name: document.getElementById("district").value,
        Soil_color: document.getElementById("soil").value,
        Crop: document.getElementById("crop").value,
        Nitrogen: parseInt(document.getElementById("nitrogen").value),
        Phosphorus: parseInt(document.getElementById("phosphorus").value),
        Potassium: parseInt(document.getElementById("potassium").value),
        pH: parseFloat(document.getElementById("ph").value),
        Rainfall: parseInt(document.getElementById("rainfall").value),
        Temperature: parseInt(document.getElementById("temperature").value)
    };

    const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    // ✅ UPDATE TEXT (FORCES CHANGE)
    fertilizerNameEl.innerText = result.fertilizer;

    // 🔥 FORCE VIDEO LINK REFRESH (timestamp trick)
    const freshLink = result.video_link + "?t=" + new Date().getTime();

    videoSection.innerHTML = `
        <p>📺 Fertilizer Usage Guide:</p>
        <a href="${freshLink}" target="_blank">
            ▶ Watch Fertilizer Usage Video
        </a>
    `;
});
