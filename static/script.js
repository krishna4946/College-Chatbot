const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

function formatMessage(text) {
    // Link ko clickable banata hai
    let escaped = text.replace(/</g, "&lt;").replace(/>/g, "&gt;");
    // https://... wale link ko <a> me badal do
    escaped = escaped.replace(/(https?:\/\/[^\s]+)/g, '<a href="$1" target="_blank" style="color:#1e3799; font-weight:bold; text-decoration:underline;">$1 🔗</a>');
    return escaped.replace(/\n/g, "<br>");
}

function addMessage(message, sender) {
    const messageDiv = document.createElement("div");
    messageDiv.className = "message " + sender;
    if (sender === "bot") {
        messageDiv.innerHTML = formatMessage(message);
    } else {
        messageDiv.textContent = message;
    }
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") return;
    addMessage(message, "user");
    userInput.value = "";
    sendBtn.disabled = true;
    const loadingMessage = document.createElement("div");
    loadingMessage.className = "message bot";
    loadingMessage.textContent = "Typing...";
    chatBox.appendChild(loadingMessage);
    chatBox.scrollTop = chatBox.scrollHeight;
    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: message })
        });
        const data = await response.json();
        loadingMessage.innerHTML = formatMessage(data.reply || "Sorry, something went wrong.");
    } catch (error) {
        loadingMessage.textContent = "Unable to connect to the server. Please try again.";
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

function askQuestion(question) {
    userInput.value = question;
    sendMessage();
}

userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !sendBtn.disabled) {
        sendMessage();
    }
});
// Company Search Filter
function searchCompany() {
    let input = document.getElementById("companySearch").value.toLowerCase();
    let cards = document.getElementsByClassName("company-card");
    for (let i = 0; i < cards.length; i++) {
        let name = cards[i].textContent.toLowerCase();
        if (name.includes(input)) {
            cards[i].style.display = "";
        } else {
            cards[i].style.display = "none";
        }
    }
}