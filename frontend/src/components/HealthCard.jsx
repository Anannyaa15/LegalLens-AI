import "./HealthCard.css";

function HealthCard({

    score,

    confidence

}) {

    let color = "#22c55e";

    if (score < 70)
        color = "#f59e0b";

    if (score < 50)
        color = "#ef4444";

    return (

        <div className="card">

            <h2>

                Contract Health

            </h2>

            <div

                className="health-score"

                style={{

                    color

                }}

            >

                {score}/100

            </div>

            <p>

                Confidence

            </p>

            <h3>

                {confidence}%

            </h3>

        </div>

    );

}

export default HealthCard;