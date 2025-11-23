/**
 * CVForge Zustand Store
 */

import { create } from 'zustand';
import { CVSchema, CVSession, ChatMessage } from '@/types/cv';

interface CVStore {
    currentSession: CVSession | null;
    cvData: CVSchema | null;
    chatHistory: ChatMessage[];
    isGenerating: boolean;
    error: string | null;

    setSession: (session: CVSession) => void;
    updateCV: (delta: Partial<CVSchema>) => void;
    setCVData: (cv: CVSchema) => void;
    addMessage: (message: ChatMessage) => void;
    setGenerating: (isGenerating: boolean) => void;
    setError: (error: string | null) => void;
    reset: () => void;
}

export const useCVStore = create<CVStore>((set) => ({
    currentSession: null,
    cvData: null,
    chatHistory: [],
    isGenerating: false,
    error: null,

    setSession: (session) => {
        set({
            currentSession: session,
            chatHistory: [],
        });
    },

    updateCV: (delta) => {
        set((state) => {
            if (!state.cvData) return state;

            return {
                cvData: {
                    ...state.cvData,
                    ...delta,
                    metadata: {
                        ...state.cvData.metadata,
                        ...delta.metadata,
                        lastUpdated: new Date().toISOString(),
                    },
                },
            };
        });
    },

    setCVData: (cv) => {
        set({ cvData: cv });
    },

    addMessage: (message) => {
        set((state) => ({
            chatHistory: [...state.chatHistory, message],
        }));
    },

    setGenerating: (isGenerating) => {
        set({ isGenerating });
    },

    setError: (error) => {
        set({ error });
    },

    reset: () => {
        set({
            currentSession: null,
            cvData: null,
            chatHistory: [],
            isGenerating: false,
            error: null,
        });
    },
}));
