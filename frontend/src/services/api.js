import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000'
});

export default async function loginUser(username, password) {
    const response = await api.get('/login', { params: { username, password } });
    return response.data;
}