function previewImage() {
    const input = document.getElementById("imageInput");
    const preview = document.getElementById("preview");
    const fileName = document.getElementById("fileName");

    if (input.files && input.files[0]) {
        fileName.innerText = input.files[0].name;

        const reader = new FileReader();

        reader.onload = function (e) {
            preview.src = e.target.result;
            preview.style.display = "block";
        };

        reader.readAsDataURL(input.files[0]);
    }
}

function predict() {
    const input = document.getElementById("imageInput");
    const result = document.getElementById("result");

    if (input.files.length === 0) {
        alert("Upload an image first");
        return;
    }

    const formData = new FormData();
    formData.append("image", input.files[0]);

    result.innerHTML = "Predicting... ⏳";

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        result.innerHTML = `
            <strong>Prediction:</strong> ${data.prediction} <br>
            <strong>Confidence:</strong> ${data.confidence}
        `;
    })
    .catch(err => {
        result.innerHTML = "Error occurred ❌";
        console.error(err);
    });
}