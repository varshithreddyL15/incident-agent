import axios from 'axios';

const BASE_URL = import.meta.env.VITE_API_URL || '';

export const analyzeIncident = async (log, sessionId, severity = 'auto') => {
  const response = await axios.post(`${BASE_URL}/analyze`, {
    log,
    session_id: sessionId,
    severity,
  });
  return response.data;
};