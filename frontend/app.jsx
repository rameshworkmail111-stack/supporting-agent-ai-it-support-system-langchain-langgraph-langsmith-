const { useState } = React;

// Markdown rendering component
function MarkdownMessage({ content }) {
    const html = marked.parse(content || "");
    const sanitizedHtml = DOMPurify.sanitize(html);

    return (
        <div
            className="markdown-content"
            dangerouslySetInnerHTML={{ __html: sanitizedHtml }}
        />
    );
}

function App() {
    const EMPLOYEE_ID = "EMP001";

    const [activeView, setActiveView] = useState("chat");
    const [query, setQuery] = useState("");
    const [messages, setMessages] = useState([
        {
            role: "assistant",
            text: "Hello! I'm your AI IT Support Assistant. Describe your technical issue and I'll help you troubleshoot it."
        }
    ]);
    const [loading, setLoading] = useState(false);

    const [tickets, setTickets] = useState([]);
    const [ticketLoading, setTicketLoading] = useState(false);
    const [ticketError, setTicketError] = useState("");
    const [ticketMessage, setTicketMessage] = useState("");

    const [issue, setIssue] = useState("");
    const [category, setCategory] = useState("general");
    const [priority, setPriority] = useState("normal");

    async function sendMessage(e) {
    e.preventDefault();
    if (!query.trim() || loading) return;

    const userQuery = query.trim();

    // Capture the previous conversation before adding the new message
    const conversationHistory = messages
        .slice(-10)
        .map(message => ({
            role: message.role,
            content: message.text
        }));

    setMessages(prev => [
        ...prev,
        { role: "user", text: userQuery }
    ]);

    setQuery("");
    setLoading(true);

    try {
        const response = await fetch("/api/v1/chat/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                query: userQuery,
                conversation_history: conversationHistory
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to process request.");
        }

        const sourceText = (data.retrieved_sources || [])
            .map(source =>
                `${source.source} (similarity: ${Number(source.similarity_score).toFixed(2)})`
            )
            .join("\n");

        setMessages(prev => [
            ...prev,
            {
                role: "assistant",
                text: data.answer,
                category: data.category,
                priority: data.priority,
                status: data.status,
                sources: sourceText
            }
        ]);

    } catch (error) {
        setMessages(prev => [
            ...prev,
            {
                role: "assistant",
                text: "Sorry, I couldn't process your request. Please check the support service and try again."
            }
        ]);

        console.error(error);

    } finally {
        setLoading(false);
    }
    }

    async function loadTickets() {
        setTicketLoading(true);
        setTicketError("");
        setTicketMessage("");

        try {
            const response = await fetch(
                `/api/v1/tickets/?employee_id=${encodeURIComponent(EMPLOYEE_ID)}`
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Unable to load tickets.");
            }

            setTickets(data.tickets || []);
        } catch (error) {
            setTicketError(error.message);
        } finally {
            setTicketLoading(false);
        }
    }

    async function createTicket(e) {
        e.preventDefault();

        if (issue.trim().length < 5) {
            setTicketError("Please enter an issue description of at least 5 characters.");
            return;
        }

        setTicketLoading(true);
        setTicketError("");
        setTicketMessage("");

        try {
            const response = await fetch("/api/v1/tickets/", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    employee_id: EMPLOYEE_ID,
                    issue_description: issue.trim(),
                    category,
                    priority
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Unable to create ticket.");
            }

            setTicketMessage(
                `Ticket ${data.ticket.ticket_id} created successfully.`
            );
            setIssue("");
            await loadTickets();

        } catch (error) {
            setTicketError(error.message);
        } finally {
            setTicketLoading(false);
        }
    }

    function openTickets() {
        setActiveView("tickets");
        loadTickets();
    }

    function openChat() {
        setActiveView("chat");
    }

    function openHistory() {
        setActiveView("history");
    }

    return (
        <div className="app">
            <aside className="sidebar">
                <div className="brand">
                    <div className="brand-icon">S</div>
                    <div>
                        <h2>Supporting Agent</h2>
                        <span>IT Employee Support</span>
                    </div>
                </div>

                <nav>
                    <div
                        className={`nav-item ${activeView === "chat" ? "active" : ""}`}
                        onClick={openChat}
                    >
                        ◈ &nbsp; AI Support Chat
                    </div>

                    <div
                        className={`nav-item ${activeView === "tickets" ? "active" : ""}`}
                        onClick={openTickets}
                    >
                        ▤ &nbsp; My Tickets
                    </div>

                    <div
                        className={`nav-item ${activeView === "history" ? "active" : ""}`}
                        onClick={openHistory}
                    >
                        ◷ &nbsp; Support History
                    </div>
                </nav>

                <div className="sidebar-bottom">
                    <div className="profile">
                        <div className="avatar">VR</div>
                        <div>
                            <strong>Valle Ramesh</strong>
                            <span>Employee Portal</span>
                        </div>
                    </div>
                </div>
            </aside>

            <main className="main">
                <header className="topbar">
                    <div>
                        <h3>IT Support Center</h3>
                        <span>AI-powered employee assistance</span>
                    </div>
                    <div className="online">
                        <span></span> Support Assistant Online
                    </div>
                </header>

                {activeView === "chat" && (
                    <>
                        <section className="welcome">
                            <span className="eyebrow">EMPLOYEE HELP DESK</span>
                            <h1>How can we help you today?</h1>
                            <p>
                                Describe your IT issue. Our AI support agent
                                will search the knowledge base and guide you.
                            </p>
                        </section>

                        <section className="chat-panel">
                            <div className="chat-header">
                                <div className="assistant-avatar">S</div>
                                <div>
                                    <strong>AI Support Assistant</strong>
                                    <span>RAG-powered IT troubleshooting</span>
                                </div>
                            </div>

                            <div className="messages">
                                {messages.map((message, index) => (
                                    <div
                                        className={`message-row ${message.role}`}
                                        key={index}
                                    >
                                        <div className="message">
                                            <div className="message-label">
                                                {message.role === "user"
                                                    ? "You"
                                                    : "Supporting Agent"}
                                            </div>

                                            <div className="message-text">
                                                <MarkdownMessage content={message.text} />
                                            </div>

                                            {message.category && (
                                                <div className="metadata">
                                                    <span>Category: {message.category}</span>
                                                    <span>Priority: {message.priority}</span>
                                                    <span>Status: {message.status}</span>
                                                </div>
                                            )}

                                            {message.sources && (
                                                <div className="sources">
                                                    <strong>Retrieved sources</strong>
                                                    <p>{message.sources}</p>
                                                </div>
                                            )}
                                        </div>
                                    </div>
                                ))}

                                {loading && (
                                    <div className="loading">
                                        Searching the IT knowledge base...
                                    </div>
                                )}
                            </div>

                            <form className="chat-input" onSubmit={sendMessage}>
                                <input
                                    value={query}
                                    onChange={e => setQuery(e.target.value)}
                                    placeholder="Describe your IT issue..."
                                    disabled={loading}
                                />
                                <button
                                    type="submit"
                                    disabled={loading || !query.trim()}
                                >
                                    Send ↑
                                </button>
                            </form>

                            <p className="disclaimer">
                                AI-generated troubleshooting guidance. Follow your
                                organization's approved IT and security procedures.
                            </p>
                        </section>
                    </>
                )}

                {activeView === "tickets" && (
                    <section className="welcome">
                        <span className="eyebrow">EMPLOYEE SERVICES</span>
                        <h1>My Support Tickets</h1>
                        <p>Create a ticket for an IT issue and track its progress.</p>

                        <section className="chat-panel ticket-panel">
                            <h3>Create a Support Ticket</h3>

                            <form onSubmit={createTicket}>
                                <label>Issue Description</label>
                                <textarea
                                    value={issue}
                                    onChange={e => setIssue(e.target.value)}
                                    placeholder="Describe your technical issue..."
                                    rows="4"
                                    required
                                />

                                <label>Issue Category</label>
                                <select
                                    value={category}
                                    onChange={e => setCategory(e.target.value)}
                                >
                                    <option value="general">General</option>
                                    <option value="networking">Networking</option>
                                    <option value="hardware">Hardware</option>
                                    <option value="software">Software</option>
                                    <option value="access">Access / Account</option>
                                    <option value="security">Security</option>
                                </select>

                                <label>Priority</label>
                                <select
                                    value={priority}
                                    onChange={e => setPriority(e.target.value)}
                                >
                                    <option value="low">Low</option>
                                    <option value="normal">Normal</option>
                                    <option value="high">High</option>
                                    <option value="critical">Critical</option>
                                </select>

                                <button type="submit" disabled={ticketLoading}>
                                    {ticketLoading ? "Processing..." : "Create Ticket"}
                                </button>
                            </form>

                            {ticketMessage && (
                                <p className="ticket-success">{ticketMessage}</p>
                            )}

                            {ticketError && (
                                <p className="ticket-error">{ticketError}</p>
                            )}
                        </section>

                        <section className="chat-panel ticket-panel">
                            <div className="ticket-heading">
                                <h3>Your Tickets</h3>
                                <button
                                    type="button"
                                    onClick={loadTickets}
                                    disabled={ticketLoading}
                                >
                                    Refresh
                                </button>
                            </div>

                            {ticketLoading && <p>Loading tickets...</p>}

                            {!ticketLoading && tickets.length === 0 && (
                                <p>No support tickets found.</p>
                            )}

                            {tickets.map(ticket => (
                                <div className="ticket-card" key={ticket.ticket_id}>
                                    <div className="ticket-heading">
                                        <strong>{ticket.ticket_id}</strong>
                                        <span className="ticket-status">
                                            {ticket.status}
                                        </span>
                                    </div>

                                    <p>{ticket.issue_description}</p>

                                    <div className="metadata">
                                        <span>Category: {ticket.category}</span>
                                        <span>Priority: {ticket.priority}</span>
                                    </div>

                                    <small>
                                        Created: {new Date(ticket.created_at).toLocaleString()}
                                    </small>

                                    {ticket.resolution_notes && (
                                        <p>
                                            Resolution: {ticket.resolution_notes}
                                        </p>
                                    )}
                                </div>
                            ))}
                        </section>
                    </section>
                )}

                {activeView === "history" && (
                    <section className="welcome">
                        <span className="eyebrow">RECENT ACTIVITY</span>
                        <h1>Support History</h1>
                        <p>Your current session's AI support conversation.</p>

                        <section className="chat-panel ticket-panel">
                            {messages.map((message, index) => (
                                <div className="ticket-card" key={index}>
                                    <strong>
                                        {message.role === "user" ? "You" : "Supporting Agent"}
                                    </strong>
                                    <p>{message.text}</p>
                                    {message.category && (
                                        <div className="metadata">
                                            <span>Category: {message.category}</span>
                                            <span>Priority: {message.priority}</span>
                                            <span>Status: {message.status}</span>
                                        </div>
                                    )}
                                </div>
                            ))}
                        </section>
                    </section>
                )}
            </main>
        </div>
    );
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);
