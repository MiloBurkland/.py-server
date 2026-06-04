const sendBtn = document.getElementById("sendBtn");
const promptBox = document.getElementById("prompt");
const responseBox = document.getElementById("response");

sendBtn.addEventListener("click", async () => {
  const message = promptBox.value;

  responseBox.innerHTML = "Thinking...";

  try {
    const response = await fetch("http://localhost:3000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        message
      })
    });

    const data = await response.json();

    responseBox.innerHTML = data.reply;
  } catch (error) {
    responseBox.innerHTML = "Error connecting to AI.";
  }
});