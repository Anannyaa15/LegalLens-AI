import { useState } from "react";

import Navbar from "../components/Navbar";
import Upload from "../components/Upload";
import SummaryCard from "../components/SummaryCard";
import RiskMeter from "../components/RiskMeter";
import HealthCard from "../components/HealthCard";
import ClauseCard from "../components/ClauseCard";
import Suggestions from "../components/Suggestions";
import MissingClauses from "../components/MissingClauses";
import RiskBadges from "../components/RiskBadges";
import Chat from "../components/Chat";
import SearchBar from "../components/SearchBar";
import DownloadButtons from "../components/DownloadButtons";

import "../styles/dashboard.css";

function Dashboard() {

    const [analysis, setAnalysis] = useState(null);

    if (!analysis) {

        return (

            <>

                <Navbar />

                <div className="dashboard">

                    <Upload setAnalysis={setAnalysis} />

                </div>

            </>

        );

    }

    const data = analysis.analysis;

    return (

        <>

            <Navbar />

            <div className="dashboard">

                <Upload setAnalysis={setAnalysis} />

                <div className="top-grid">

                    <SummaryCard
                        summary={data.summary}
                    />

                    <div className="score-grid">

                        <RiskMeter
                            score={data.risk_score}
                            level={data.risk_level}
                        />

                        <HealthCard
                            score={data.health_score}
                            confidence={data.confidence}
                        />

                    </div>

                </div>

                <div className="section-title">

                    Contract Clauses

                </div>

                <ClauseCard
                    title="Termination Clause"
                    text={data.termination_clause}
                />

                <ClauseCard
                    title="Confidentiality Clause"
                    text={data.confidentiality_clause}
                />

                <ClauseCard
                    title="Liability Clause"
                    text={data.liability_clause}
                />

                <div className="double-grid">

                    <MissingClauses
                        clauses={data.missing_clauses}
                    />

                    <RiskBadges
                        flags={data.risk_flags}
                    />

                </div>

                <Suggestions
                    suggestions={data.suggestions}
                />

                <SearchBar
                    contractText={analysis.contract_text}
                />

                <Chat
                    contractText={analysis.contract_text}
                />

                <DownloadButtons />

            </div>

        </>

    );

}

export default Dashboard;