import React, { useState, useRef, useEffect } from 'react';
import { Send, AlertCircle, Bot, User } from 'lucide-react';
import type { Message } from './types/chat';
import { sendChatMessage } from './api/chat';

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: 'assistant',
      content: 'Hello! I am your AI support assistant. How can I help you today? (e.g. ask about order 12345)'
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [escalated, setEscalated] = useState(false);

  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMsg: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: input.trim()
    };

    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);

    try {
      const response = await sendChatMessage(userMsg.content, messages);

      const assistantMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.message
      };

      setMessages(prev => [...prev, assistantMsg]);

      if (response.escalated) {
        setEscalated(true);
      }
    } catch (error) {
      console.error('Failed to send message:', error);
      const errorMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: 'I apologize, but I am having trouble connecting to the server. Please try again.'
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4 font-sans">
      <div className="w-full max-w-2xl bg-white rounded-xl shadow-lg overflow-hidden flex flex-col h-[800px] max-h-[90vh]">

        {/* Header */}
        <div className="bg-indigo-600 text-white p-4 flex items-center justify-between shadow-sm z-10">
          <div className="flex items-center space-x-3">
            <div className="bg-white/20 p-2 rounded-lg">
              <Bot size={24} />
            </div>
            <div>
              <h1 className="font-semibold text-lg">AI Support Agent</h1>
              <p className="text-indigo-200 text-sm">Always here to help</p>
            </div>
          </div>
          {escalated && (
            <div className="flex items-center text-amber-200 bg-amber-900/30 px-3 py-1 rounded-full text-sm">
              <AlertCircle size={14} className="mr-1.5" />
              <span>Human Support</span>
            </div>
          )}
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-6 bg-gray-50/50">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`flex max-w-[80%] ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>

                {/* Avatar */}
                <div className={`flex-shrink-0 flex items-center justify-center w-8 h-8 rounded-full ${msg.role === 'user' ? 'bg-indigo-100 text-indigo-600 ml-3' : 'bg-gray-200 text-gray-600 mr-3'
                  }`}>
                  {msg.role === 'user' ? <User size={16} /> : <Bot size={16} />}
                </div>

                {/* Bubble */}
                <div className={`px-4 py-3 rounded-2xl shadow-sm ${msg.role === 'user'
                  ? 'bg-indigo-600 text-white rounded-tr-sm'
                  : 'bg-white text-gray-800 border border-gray-100 rounded-tl-sm'
                  }`}>
                  <p className="whitespace-pre-wrap text-[15px] leading-relaxed">
                    {msg.content}
                  </p>
                </div>

              </div>
            </div>
          ))}

          {isLoading && (
            <div className="flex justify-start">
              <div className="flex flex-row max-w-[80%]">
                <div className="flex-shrink-0 flex items-center justify-center w-8 h-8 rounded-full bg-gray-200 text-gray-600 mr-3">
                  <Bot size={16} />
                </div>
                <div className="bg-white px-5 py-4 rounded-2xl rounded-tl-sm shadow-sm border border-gray-100 flex items-center space-x-2">
                  <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce"></div>
                  <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce [animation-delay:0.2s]"></div>
                  <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce [animation-delay:0.4s]"></div>
                </div>
              </div>
            </div>
          )}
          <div ref={bottomRef} className="h-2" />
        </div>

        {/* Input */}
        <div className="p-4 bg-white border-t border-gray-100">
          <form
            onSubmit={handleSubmit}
            className="flex items-center bg-gray-50 border border-gray-200 rounded-full pr-2 focus-within:ring-2 focus-within:ring-indigo-500/20 focus-within:border-indigo-500 transition-all"
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={escalated ? "A human agent will be with you shortly..." : "Type your message..."}
              disabled={isLoading || escalated}
              className="flex-1 bg-transparent px-6 py-4 outline-none text-gray-700 disabled:opacity-50"
            />
            <button
              type="submit"
              disabled={!input.trim() || isLoading || escalated}
              className="p-3 bg-indigo-600 text-white rounded-full hover:bg-indigo-700 disabled:opacity-50 disabled:hover:bg-indigo-600 transition-colors"
            >
              <Send size={18} className="translate-x-[1px] translate-y-[-1px]" />
            </button>
          </form>
          <div className="text-center mt-3">
            <span className="text-xs text-gray-400 font-medium tracking-wide flex items-center justify-center gap-1">
              <Bot size={12} />
              AI Support Demo
            </span>
          </div>
        </div>

      </div>
    </div>
  );
}

export default App;
