function Suggestions({

    suggestions

}) {

    return (

        <div className="card">

            <h2>

                AI Suggestions

            </h2>

            <ul>

                {

                    suggestions.map(

                        (

                            suggestion,

                            index

                        ) =>

                            <li

                                key={index}

                            >

                                ✅ {suggestion}

                            </li>

                    )

                }

            </ul>

        </div>

    );

}

export default Suggestions;