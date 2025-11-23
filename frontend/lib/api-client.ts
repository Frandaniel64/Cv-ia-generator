/**
 * CVForge API Client
 */

import axios, { AxiosInstance } from 'axios';

class APIClient {
    private client: AxiosInstance;

    constructor() {
        this.client = axios.create({
            baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        this.client.interceptors.request.use(
            (config) => {
                const token = this.getToken();
                if (token) {
                    config.headers.Authorization = `Bearer ${token}`;
                }
                return config;
            },
            (error) => Promise.reject(error)
        );

        this.client.interceptors.response.use(
            (response) => response,
            async (error) => {
                if (error.response?.status === 401) {
                    this.removeToken();
                    if (typeof window !== 'undefined') {
                        window.location.href = '/login';
                    }
                }
                return Promise.reject(error);
            }
        );
    }

    private getToken(): string | null {
        if (typeof window !== 'undefined') {
            return localStorage.getItem('access_token');
        }
        return null;
    }

    private setToken(token: string): void {
        if (typeof window !== 'undefined') {
            localStorage.setItem('access_token', token);
        }
    }

    private removeToken(): void {
        if (typeof window !== 'undefined') {
            localStorage.removeItem('access_token');
        }
    }

    async get(url: string) {
        const response = await this.client.get(url);
        return response.data;
    }

    async post(url: string, data: any) {
        const response = await this.client.post(url, data);
        return response.data;
    }

    async put(url: string, data: any) {
        const response = await this.client.put(url, data);
        return response.data;
    }

    async delete(url: string) {
        const response = await this.client.delete(url);
        return response.data;
    }

    logout(): void {
        this.removeToken();
    }
}

export const apiClient = new APIClient();
