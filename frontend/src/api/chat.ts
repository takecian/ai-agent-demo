import axios from 'axios';
import type { ChatResponse, Message } from '../types/chat';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export const sendChatMessage = async (
    message: string,
    history: Message[]
): Promise<ChatResponse> => {
    // We only send user and assistant messages for history, not tool calls directly
    const filteredHistory = history
        .filter(m => m.role === 'user' || m.role === 'assistant')
        .map(m => ({
            role: m.role,
            content: m.content
        }));

    const response = await axios.post(`${API_BASE_URL}/chat`, {
        message,
        history: filteredHistory
    });

    return response.data;
};
