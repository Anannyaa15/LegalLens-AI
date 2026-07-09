function ClauseCard({

    title,

    text

}) {

    const found = text && text.trim().length > 0;

    return (

        <div className="card">

            <div

                style={{

                    display: "flex",

                    justifyContent: "space-between",

                    alignItems: "center"

                }}

            >

                <h2>

                    {title}

                </h2>

                <span>

                    {

                        found

                            ?

                            "🟢 Found"

                            :

                            "🔴 Missing"

                    }

                </span>

            </div>

            <p>

                {

                    found

                        ?

                        text

                        :

                        "Clause not found."

                }

            </p>

        </div>

    );

}

export default ClauseCard;