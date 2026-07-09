import { useState } from "react";
import axios from "axios";

function Upload({ setAnalysis }) {

    const [file, setFile] = useState(null);

    const [loading, setLoading] = useState(false);

    const uploadFile = async () => {

        if (!file) {

            alert("Please choose a PDF");

            return;

        }

        setLoading(true);

        const formData = new FormData();

        formData.append("file", file);

        try {

            const response = await axios.post(

                "http://127.0.0.1:8000/analyze",

                formData

            );

            setAnalysis(response.data);

        }

        catch {

            alert("Analysis Failed");

        }

        finally {

            setLoading(false);

        }

    };

    return (

        <div className="upload-card">

            <div className="upload-icon">

                📄

            </div>

            <h2>

                Upload Contract

            </h2>

            <p>

                Supported Format : PDF

            </p>

            <input

                type="file"

                accept=".pdf"

                onChange={(e)=>setFile(e.target.files[0])}

            />

            <button

                onClick={uploadFile}

            >

                {

                    loading ?

                    "Analyzing Contract..."

                    :

                    "🚀 Analyze Contract"

                }

            </button>

        </div>

    );

}

export default Upload;