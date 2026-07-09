import "./RiskMeter.css";

function RiskMeter({ score, level }) {

    const percentage = score * 10;

    let color = "#22c55e";

    if (score >= 4)
        color = "#f59e0b";

    if (score >= 7)
        color = "#ef4444";

    return (

        <div className="card">

            <h2>Risk Analysis</h2>

            <div
                className="circle"
                style={{
                    background: `conic-gradient(${color} ${percentage}%, #e5e7eb ${percentage}%)`
                }}
            >

                <div className="inner-circle">

                    <h1>{score}/10</h1>

                </div>

            </div>

            <h3
                style={{
                    color: color
                }}
            >

                {level} Risk

            </h3>

        </div>

    );

}

export default RiskMeter;