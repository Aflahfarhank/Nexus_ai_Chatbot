
import { useState } from "react";
import { sendMessage } from "./services/api";
import "./App.css";

function App() {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState("");
    const [loading, setLoading] = useState(false);

    async function handleSend() {
        if (!input.trim() || loading) return;

        const userMessage = {
            role: "user",
            content: input
        };

        setMessages(prev => [...prev, userMessage]);
        setInput("");
        setLoading(true);

        try {
            const data = await sendMessage(userMessage.content);

            setMessages(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: data.reply
                }
            ]);
        } catch (error) {
            setMessages(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: "Sorry, something went wrong."
                }
            ]);
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="app">
            <aside className="sidebar">
                <h2>Nexus AI</h2>
                <p>Your intelligent assistant</p>
                <button onClick={() => setMessages([])}>
                    + New Chat
                </button>
            </aside>

            <main className="chat">
                <header>
                    <h2>AI Assistant</h2>
                </header>

                <section className="messages">
                    {messages.map((msg, index) => (
                        <div
                            key={index}
                            className={`message ${msg.role}`}
                        >
                            <strong>{msg.role === "user" ? "You" : "Nexus AI"}</strong>
                            <p>{msg.content}</p>
                        </div>
                    ))}

                    {loading && <p>AI is thinking...</p>}
                </section>

                <footer>
                    <input
                        value={input}
                        onChange={e => setInput(e.target.value)}
                        onKeyDown={e => {
                            if (e.key === "Enter") handleSend();
                        }}
                        placeholder="Ask Nexus AI anything..."
                    />

                    <button onClick={handleSend} disabled={loading}>
                        Send
                    </button>
                </footer>
            </main>
        </div>
      
    );
}

export default App;