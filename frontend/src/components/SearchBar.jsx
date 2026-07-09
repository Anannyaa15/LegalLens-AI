import { useState } from "react";
import API from "../services/api";

function SearchBar({ contractText }) {

    const [query, setQuery] = useState("");

    const [results, setResults] = useState([]);

    const [loading, setLoading] = useState(false);

    const search = async () => {

        if (!query.trim()) return;

        setLoading(true);

        try {

            const response = await API.post(
                       "/search",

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