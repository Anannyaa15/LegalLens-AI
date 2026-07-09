import axios from "axios";

const API = axios.create({
  baseURL: "https://legallens-ai-backend.onrender.com"
});

export default API;