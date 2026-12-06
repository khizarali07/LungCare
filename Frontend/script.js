// function detectCancer() {
//     const fileInput = document.getElementById('lungImage');
//     const resultDiv = document.getElementById('result');
//     if (fileInput.files.length > 0) {
//         resultDiv.innerHTML = 'Analyzing...';
//         setTimeout(() => {
//             const randomResult = Math.random() > 0.5 ? 'No signs of lung cancer detected.' : 'Potential signs of lung cancer detected. Consult a doctor.';
//             resultDiv.innerHTML = randomResult;
//         }, 2000);
//     } else {
//         resultDiv.innerHTML = 'Please upload an image.';
//     }
// }

function searchContent() {
  const query = document.getElementById("searchInput").value.toLowerCase();
  const pages = [
    {
      id: "precautions",
      url: "precautions.html",
      content:
        "avoid smoking, limit exposure to chemicals, regular check-ups, radon, pollutants, ventilation",
    },
    {
      id: "diet",
      url: "diet.html",
      content:
        "fruits, vegetables, whole grains, lean proteins, avoid processed foods, hydration, antioxidants",
    },
    {
      id: "symptoms",
      url: "symptoms.html",
      content:
        "persistent cough, chest pain, shortness of breath, weight loss, fatigue, hoarseness, blood",
    },
  ];

  let found = false;
  pages.forEach((page) => {
    if (page.content.toLowerCase().includes(query)) {
      window.location.href = page.url;
      found = true;
    }
  });

  if (!found) {
    alert('No results found for "' + query + '".');
  }
}

