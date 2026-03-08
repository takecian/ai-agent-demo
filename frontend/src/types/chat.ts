export interface Message {
    id: string;
    role: 'user' | 'assistant' | 'system' | 'tool';
    content: string;
}

export interface ChatResponse {
    message: string;
    escalated: boolean;
}
