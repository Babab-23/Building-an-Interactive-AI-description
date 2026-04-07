function speak(text) {
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    window.speechSynthesis.speak(speech);
}

// Random responses
const greetings = [
    "Hello there!",
    "Hi, how can I help you?",
    "Hey! What's up?"
];

const jokes = [
    "Why did the computer catch a cold? Because it left its Windows open!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? Because he used up all his cache!"
];

// Command handler
function handleCommand(command) {
    command = command.toLowerCase();

    if (command.includes("hello") || command.includes("hi")) {
        let response = greetings[Math.floor(Math.random() * greetings.length)];
        speak(response);
    } 
    else if (command.includes("joke")) {
        let joke = jokes[Math.floor(Math.random() * jokes.length)];
        speak(joke);
    } 
    else if (command.includes("your name")) {
        speak("I am your Voice Master AI assistant.");
    } 
    else if (command.includes("stop")) {
        window.speechSynthesis.cancel();
    } 
    else {
        speak("Sorry, I don't understand that command.");
    }
}

// Example usage (you can replace this with input later)
handleCommand("tell me a joke");