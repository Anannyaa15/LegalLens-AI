function DownloadButtons() {

    const downloadCSV=()=>{

        window.open(

            "http://127.0.0.1:8000/download-report"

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