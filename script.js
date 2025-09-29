function sendQuery() {
    let query = document.getElementById("query-options").value;
    if (query === "") {
        alert("Please select a question!");
        return;
    }

    let chatBox = document.getElementById("chat-box");
    
    // Add User Query to Chat Box
    let userMessage = `<p><strong>You:</strong> ${query}</p>`;
    chatBox.innerHTML += userMessage;

    // Send request to Flask API
    fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: query })
    })
    .then(response => response.json())
    .then(data => {
        // Add Bot Response to Chat Box
        let botMessage = `<p><strong>Bot:</strong> ${data.response}</p>`;
        chatBox.innerHTML += botMessage;
        chatBox.scrollTop = chatBox.scrollHeight;  // Auto-scroll
    })
    .catch(error => console.error("Error:", error));
}
