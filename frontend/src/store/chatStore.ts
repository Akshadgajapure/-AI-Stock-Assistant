import { create } from 'zustand'

export interface ChatMessage {
  id: string
  content: string
  role: 'user' | 'assistant'
  timestamp: Date
}

export interface ChatSession {
  id: string
  title: string
  messages: ChatMessage[]
  createdAt: Date
  updatedAt: Date
}

interface ChatStore {
  sessions: ChatSession[]
  currentSessionId: string | null
  currentMessages: ChatMessage[]
  isLoading: boolean
  error: string | null
  
  addSession: (session: ChatSession) => void
  setCurrentSession: (sessionId: string) => void
  addMessage: (message: ChatMessage) => void
  setLoading: (loading: boolean) => void
  setError: (error: string | null) => void
  clearMessages: () => void
}

export const useChatStore = create<ChatStore>((set) => ({
  sessions: [],
  currentSessionId: null,
  currentMessages: [],
  isLoading: false,
  error: null,
  
  addSession: (session) => set((state) => ({
    sessions: [session, ...state.sessions],
    currentSessionId: session.id,
    currentMessages: session.messages,
  })),
  
  setCurrentSession: (sessionId) => set((state) => {
    const session = state.sessions.find((s) => s.id === sessionId)
    return {
      currentSessionId: sessionId,
      currentMessages: session?.messages || [],
    }
  }),
  
  addMessage: (message) => set((state) => ({
    currentMessages: [...state.currentMessages, message],
  })),
  
  setLoading: (loading) => set({ isLoading: loading }),
  setError: (error) => set({ error }),
  clearMessages: () => set({ currentMessages: [] }),
}))
