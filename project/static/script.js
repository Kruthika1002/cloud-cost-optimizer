// Wait until DOM is fully loaded
document.addEventListener("DOMContentLoaded", () => {
  let latestResults = [];

  // ========== ADVICE LOGIC ==========
  const manualBtn = document.getElementById("manual-btn");
  const simulateBtn = document.getElementById("simulate-btn");
  const manualInput = document.getElementById("manual-input");
  const profileInput = document.getElementById("profile-input");
  const usageDropdown = document.getElementById("usage-type");
  const analyzeBtn = document.getElementById("analyze-btn");
  const manualForm = document.getElementById("manual-form");
  const resultsDiv = document.getElementById("results");
  const downloadSection = document.getElementById("download-section");
  const downloadBtn = document.getElementById("download-report-btn");

  manualBtn?.addEventListener("click", () => {
    manualInput.style.display = "block";
    profileInput.style.display = "none";
    resultsDiv.style.display = "none";
    downloadSection.style.display = "none";
  });

  simulateBtn?.addEventListener("click", () => {
    manualInput.style.display = "none";
    profileInput.style.display = "block";
    resultsDiv.style.display = "none";
    downloadSection.style.display = "none";
    fetchProfiles();
  });

  function fetchProfiles() {
    fetch("/simulate-profiles")
      .then((res) => res.json())
      .then((data) => {
        usageDropdown.innerHTML = "";
        data.profiles.forEach((profile) => {
          const option = document.createElement("option");
          option.value = profile.id;
          option.textContent = profile.description;
          usageDropdown.appendChild(option);
        });
      })
      .catch((err) => console.error("Error fetching profiles:", err));
  }

  analyzeBtn?.addEventListener("click", () => {
    const selectedProfile = usageDropdown.value;
    fetch(`/simulate/${selectedProfile}`)
      .then((res) => res.json())
      .then((data) => sendForAnalysis(data.resources))
      .catch((err) => console.error("Simulation error:", err));
  });

  manualForm?.addEventListener("submit", (e) => {
    e.preventDefault();
    const cpu = parseFloat(document.getElementById("cpu").value);
    const memory = parseFloat(document.getElementById("memory").value);
    const hours = parseInt(document.getElementById("hours").value);
    const storage = parseFloat(document.getElementById("storage").value);

    const resource = [{
      cpu_usage: cpu,
      mem_usage: memory,
      hours_used: hours,
      storage_gb: storage
    }];
    sendForAnalysis(resource);
  });

  function sendForAnalysis(resourceList) {
    fetch("/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ resources: resourceList })
    })
      .then((res) => res.json())
      .then((data) => {
        latestResults = data.results;
        showResults(latestResults);
        downloadSection.style.display = "block";
      })
      .catch((err) => console.error("Analyze error:", err));
  }

  function showResults(results) {
    resultsDiv.innerHTML = "<h3>Recommendation</h3>";
    results.forEach((r) => {
      resultsDiv.innerHTML += `
        <div class="result-box">
          <p><strong>Provider:</strong> ${r.cloud_provider}</p>
          <p><strong>Instance:</strong> ${r.instance_type}</p>
          <p><strong>Region:</strong> ${r.region}</p>
          <p><strong>Plan:</strong> ${r.pricing_plan}</p>
          <p><strong>Estimated Cost:</strong> $${r.estimated_cost.toFixed(2)}</p>
        </div>`;
    });
    resultsDiv.style.display = "block";
  }

  downloadBtn?.addEventListener("click", () => {
    fetch("/report", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ results: latestResults })
    })
      .then((response) => response.blob())
      .then((blob) => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "cloud_cost_report.pdf";
        document.body.appendChild(a);
        a.click();
        a.remove();
        window.URL.revokeObjectURL(url);
      })
      .catch((err) => console.error("Report error:", err));
  });

  // ======== COMPARE LOGIC (COMBINED) ========
const compareForm = document.getElementById("compareForm");
const compareResult = document.getElementById("compareResult");
const compareDownloadBtn = document.getElementById("compare-download-report-btn");
const compareDownloadSection = document.getElementById("compareDownloadSection");

if (compareForm && compareResult) {
  compareForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(compareForm);
    const resource = {
      cloud_provider: formData.get("cloud_provider"),
      region: formData.get("region"),
      instance_type: formData.get("instance_type"),
      cpu_usage: parseFloat(formData.get("cpu_usage")),
      mem_usage: parseFloat(formData.get("mem_usage")),
      hours_used: parseInt(formData.get("hours_used")),
      storage_gb: parseInt(formData.get("storage_gb"))
    };

    try {
      const response = await fetch("/compare", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ resource })
      });

      const result = await response.json();
      compareResult.innerHTML = "";
      compareDownloadSection.style.display = "none";

      if (result.error) {
        compareResult.innerHTML = `<p style="color:red;">${result.error}</p>`;
        return;
      }

      let html = `<h3>Your Current Configuration</h3>
        <div class="result-box">
          <p><strong>Provider:</strong> ${result.current.cloud_provider}</p>
          <p><strong>Region:</strong> ${result.current.region}</p>
          <p><strong>Instance:</strong> ${result.current.instance_type}</p>
          <p><strong>Estimated Cost:</strong> $${result.current.estimated_cost.toFixed(2)}</p>
        </div>`;

      latestResults = [result.current];

      if (result.cheaper_alternative) {
        html += `<hr><h3>Cheaper Alternative Found</h3>
          <div class="result-box">
            <p><strong>Provider:</strong> ${result.cheaper_alternative.cloud_provider}</p>
            <p><strong>Region:</strong> ${result.cheaper_alternative.region}</p>
            <p><strong>Instance:</strong> ${result.cheaper_alternative.instance_type}</p>
            <p><strong>Estimated Cost:</strong> $${result.cheaper_alternative.estimated_cost.toFixed(2)}</p>
          </div>
          <p style="color:green;"><b>${result.message}</b></p>`;
        latestResults.push(result.cheaper_alternative);
      } else {
        html += `<p style="color:green;"><b>${result.message}</b></p>`;
      }

      compareResult.innerHTML = html;
      compareDownloadSection.style.display = "block";

    } catch (err) {
      console.error("Compare error:", err);
      compareResult.innerHTML = `<p style="color:red;">An error occurred while comparing cloud options.</p>`;
    }
  });
}

compareDownloadBtn?.addEventListener("click", () => {
  fetch("/report", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ results: latestResults })
  })
    .then((response) => response.blob())
    .then((blob) => {
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "compare_cloud_cost_report.pdf";
      document.body.appendChild(a);
      a.click();
      a.remove();
      window.URL.revokeObjectURL(url);
    })
    .catch((err) => {
      console.error("Compare Report error:", err);
      alert("Failed to download the report.");
    });
});

});