const input = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");

async function sendMessage() {
    const message = input.value.trim();

    if (message === "") {
        return;
    }

    // Display user message
    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;
    addTimestamp(userDiv);

    chatBox.appendChild(userDiv);
    saveChatHistory();
    const typingDiv = document.createElement("div");

typingDiv.className = "bot-message";
typingDiv.textContent = "Bot is typing...";

chatBox.appendChild(typingDiv);

chatBox.scrollTop = chatBox.scrollHeight;

chatBox.scrollTop = chatBox.scrollHeight;
    input.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        // Send message to Flask backend
        const response = await fetch("/chat", {
            
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();
        
            typingDiv.remove();
        // Display bot response
        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = data.response;
        addTimestamp(botDiv);
        chatBox.appendChild(botDiv);
        saveChatHistory();

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
            typingDiv.remove();
        const errorDiv = document.createElement("div");
        errorDiv.className = "bot-message";
        errorDiv.textContent = "Sorry, something went wrong. Please try again.";

        chatBox.appendChild(errorDiv);
    }
}

// Send message using Enter key
input.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
async function checkEligibility() {

    const course = document.getElementById("course").value;
    const percentage = document.getElementById("percentage").value;
    const result = document.getElementById("eligibility-result");

    if (percentage === "") {
        result.textContent = "Please enter your percentage.";
        return;
    }

    try {
        const response = await fetch("/eligibility", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                course: course,
                percentage: percentage
            })
        });

        const data = await response.json();

        result.textContent = data.response;

    } catch (error) {
        result.textContent = "Something went wrong. Please try again.";
    }
}
function quickMessage(message) {
    input.value = message;
    sendMessage();
}
// Save Chat History
function saveChatHistory() {
    const messages = [];

    document.querySelectorAll(".chat-box > div").forEach(message => {
        messages.push({
            text: message.textContent,
            type: message.className
        });
    });

    localStorage.setItem("admission-chat-history", JSON.stringify(messages));
}


// Load Chat History
function loadChatHistory() {
    const savedMessages = JSON.parse(
        localStorage.getItem("admission-chat-history") || "[]"
    );

    chatBox.innerHTML = "";

    if (savedMessages.length === 0) {
        const welcome = document.createElement("div");
        welcome.className = "bot-message";
        welcome.textContent =
            "Hello! Welcome to the AI College Admission Assistant. How can I help you today?";

        chatBox.appendChild(welcome);
        return;
    }

    savedMessages.forEach(message => {
        const div = document.createElement("div");
        div.className = message.type;
        div.textContent = message.text;

        chatBox.appendChild(div);
    });

    chatBox.scrollTop = chatBox.scrollHeight;
}

// Load history when website opens
window.addEventListener("load", loadChatHistory);
// Clear Chat History
function clearChat() {

    const confirmClear = confirm(
        "Are you sure you want to clear chat history?"
    );

    if (confirmClear) {

        localStorage.removeItem("admission-chat-history");

        chatBox.innerHTML = "";

        const welcome = document.createElement("div");
        welcome.className = "bot-message";
        welcome.textContent =
            "Hello! Welcome to the AI College Admission Assistant. How can I help you today?";

        chatBox.appendChild(welcome);
    }
}
// Add Message with Timestamp
function addTimestamp(messageDiv) {
    const time = document.createElement("small");

    time.className = "message-time";

    time.textContent = new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

    messageDiv.appendChild(time);
}