import axios from "axios";

export default axios.create({
  baseURL: "/api",
  headers: {
    "X-API-Key": "YOUR_API_KEY"
  }
});
