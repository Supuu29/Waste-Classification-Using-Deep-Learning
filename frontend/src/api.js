
import axios from "axios";

const API = axios.create({
  baseURL: "https://waste-classification-api-mx2i.onrender.com",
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
