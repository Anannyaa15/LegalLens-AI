import { useState } from "react";
import axios from "axios";

function SearchBar({ contractText }) {

    const [query, setQuery] = useState("");

    const [results, setResults] = useState([]);

    const [loading, setLoading] = useState(false);

    const search = async () => {

        if (!query.trim()) return;

        setLoading(true);

        try {

            const response = await axios.post(

                "http://127.0.0.1:8000/search",

                {

                    query,

                    contract_text: contractText

                }

            );

            setResults(

                response.data.results

            );

        }

        catch {

            alert("Search Failed");

        }

        setLoading(false);

    }

    return (

        <div className="card">

            <h2>

                🔍 AI Semantic Search

            </h2>

            <input

                type="text"

                placeholder="Search anything..."

                value={query}

                onChange={(e)=>

                    setQuery(e.target.value)

                }

            />

            <button

                onClick={search}

            >

                {

                    loading ?

                    "Searching..." :

                    "Search"

                }

            </button>

            {

                results.map(

                    (

                        result,

                        index

                    )=>

                    <div

                        key={index}

                        className="search-result"

                    >

                        <strong>

                            Score :

                            {result.score}

                        </strong>

                        <p>

                            {result.text}

                        </p>

                    </div>

                )

            }

        </div>

    )

}

export default SearchBar;