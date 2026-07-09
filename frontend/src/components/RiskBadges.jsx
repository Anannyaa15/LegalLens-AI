function RiskBadges({

    flags

}) {

    return (

        <div className="card">

            <h2>

                Risk Flags

            </h2>

            <div>

                {

                    flags.map(

                        (

                            item,

                            index

                        ) =>

                            <span

                                key={index}

                                style={{

                                    background: "#ef4444",

                                    color: "white",

                                    padding: "8px 14px",

                                    borderRadius: "8px",

                                    marginRight: "10px",

                                    marginBottom: "10px",

                                    display: "inline-block"

                                }}

                            >

                                {item}

                            </span>

                    )

                }

            </div>

        </div>

    );

}

export default RiskBadges;