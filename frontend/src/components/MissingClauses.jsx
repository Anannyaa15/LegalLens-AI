function MissingClauses({

    clauses

}) {

    return (

        <div className="card">

            <h2>

                Missing Clauses

            </h2>

            {

                clauses.length === 0 ?

                    <h3>

                        🎉 No Missing Clauses

                    </h3>

                    :

                    clauses.map(

                        (

                            clause,

                            index

                        ) =>

                            <div

                                key={index}

                            >

                                ❌ {clause}

                            </div>

                    )

            }

        </div>

    );

}

export default MissingClauses;