import { useEffect, useRef, useState } from "react";
import axios from "axios";

function Chat({ contractText }) {

    const [question, setQuestion] = useState("");

    const [messages, setMessages] = useState([]);

    const [loading, setLoading] = useState(false);

    const chatEndRef = useRef(null);

    useEffect(() => {

        chatEndRef.current?.scrollIntoView({

            behavior: "smooth"

        });

    }, [messages]);

    const askQuestion = async () => {

        if (!question.trim()) return;

        const userMessage = {

            sender: "user",

            text: question

        };

        setMessages((prev) => [

            ...prev,

            userMessage

        ]);

        setLoading(true);

        try {

            const response = await axios.post(

                "http://127.0.0.1:8000/chat",

                {

                    question,

                    contract_text: contractText

                }

            );

            const botMessage = {

                sender: "bot",

                text: response.data.answer

            };

            setMessages((prev) => [

                ...prev,

                botMessage

            ]);

        }

        catch {

            setMessages((prev) => [

                ...prev,

                {

                    sender: "bot",

                    text: "Something went wrong."

                }

            ]);

        }

        setQuestion("");

        setLoading(false);

    };

    const suggestedQuestions = [

        "Summarize this contract",

        "Who can terminate the contract?",

        "Explain the liability clause",

        "What are the confidentiality obligations?",

        "Are there any payment terms?"

    ];

    return (

        <div className="card">

            <h2>

                💬 AI Contract Assistant

            </h2>

            <div className="suggestions-row">

                {

                    suggestedQuestions.map(

                        (item, index) => (

                            <button

                                key={index}

                                className="suggestion-btn"

                                onClick={() =>

                                    setQuestion(item)

                                }

                            >

                                {item}

                            </button>

                        )

                    )

                }

            </div>

            <div className="chat-window">

                {

                    messages.length === 0 &&

                    <div className="empty-chat">

                        Ask anything about the uploaded contract.

                    </div>

                }

                {

                    messages.map(

                        (

                            message,

                            index

                        ) => (

                            <div

                                key={index}

                                className={

                                    message.sender === "user"

                                        ?

                                        "user-message"

                                        :

                                        "bot-message"

                                }

                            >

                                {message.text}

                            </div>

                        )

                    )

                }

                {

                    loading &&

                    <div className="bot-message">

                        Thinking...

                    </div>

                }

                <div ref={chatEndRef} />

            </div>

            <div className="chat-input-row">

                <input

                    type="text"

                    placeholder="Ask a question..."

                    value={question}

                    onChange={(e) =>

                        setQuestion(

                            e.target.value

                        )

                    }

                    onKeyDown={(e) => {

                        if (e.key === "Enter") {

                            askQuestion();

                        }

                    }}

                />

                <button

                    onClick={askQuestion}

                >

                    Send

                </button>

            </div>

        </div>

    );

}

export default Chat;