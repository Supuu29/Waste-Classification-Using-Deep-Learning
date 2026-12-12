
import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:5000",
});

export const predictWaste = (formData) => {
  return API.post("/predict", formData);
};

export const getPredictionHistory = () => {
  return API.get("/history");
};

export const getAnalytics = () => {
  return API.get("/analytics");
};
