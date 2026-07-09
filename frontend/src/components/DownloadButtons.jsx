function DownloadButtons() {

    const downloadCSV=()=>{

       window.open(
    "https://legallens-ai-backend.onrender.com/download-report"
);
    }

    return(

        <div

            style={{

                display:"flex",

                gap:"20px",

                margin:"30px 0"

            }}

        >

            <button

                onClick={downloadCSV}

            >

                📥 Download CSV

            </button>

            <button>

                📄 PDF Report

            </button>

        </div>

    )

}

export default DownloadButtons;