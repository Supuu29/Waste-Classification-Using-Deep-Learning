import axios from "axios";

const API = axios.create({
    baseURL: "http://127.0.0.1:5000"
});

export const predictWaste = (formData) => {
    return API.post("/predict", formData, {
        headers: {
            "Content-Type": "multipart/form-data"
        }
    });
};
export const getPredictionHistory = () => {
    return API.get("/history");
};
export default API;
