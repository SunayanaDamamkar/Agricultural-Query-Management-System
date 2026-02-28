function sendQuery() {
    let query = document.getElementById("query").value;

    fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: query })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("response").innerText = data.response;
    });
}

function uploadImage() {
    let file = document.getElementById("imageUpload").files[0];
    let formData = new FormData();
    formData.append("file", file);

    fetch("http://127.0.0.1:8000/upload-image", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("response").innerText =
            "Disease: " + data.disease + "\nAdvice: " + data.advice;
    });
}

function startVoice() {
    const recognition = new webkitSpeechRecognition();
    recognition.lang = 'hi-IN';
    recognition.start();
    recognition.onresult = function(event) {
        document.getElementById("query").value =
        event.results[0][0].transcript;
    };
}