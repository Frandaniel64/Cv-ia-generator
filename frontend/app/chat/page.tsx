"use client"

import { useState, useEffect, useRef } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'

interface Message {
    id: string
    role: 'user' | 'assistant'
    content: string
    timestamp: string
}

interface CVData {
    personal_info?: {
        name?: string
        email?: string
        phone?: string
        location?: string
    }
    experience?: Array<{
        title?: string
        company?: string
        start_date?: string
        end_date?: string
        description?: string
    }>
    education?: Array<{
        degree?: string
        institution?: string
        field?: string
    }>
    skills?: string[]
    languages?: Array<{
        language?: string
        level?: string
    }>
}

interface Session {
    id: string
    target_role: string
    status: string
    cv_data: CVData
    chat_history: Message[]
}

export default function ChatPage() {
    const router = useRouter()
    const [session, setSession] = useState<Session | null>(null)
    const [messages, setMessages] = useState<Message[]>([])
    const [inputMessage, setInputMessage] = useState('')
    const [isLoading, setIsLoading] = useState(false)
    const [isSending, setIsSending] = useState(false)
    const messagesEndRef = useRef<HTMLDivElement>(null)

    useEffect(() => {
        // Verificar autenticación
        const token = localStorage.getItem('access_token')
        if (!token) {
            router.push('/login')
            return
        }

        // Crear nueva sesión
        createNewSession()
    }, [router])

    useEffect(() => {
        // Auto-scroll al último mensaje
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    }, [messages])

    const createNewSession = async () => {
        setIsLoading(true)
        try {
            const token = localStorage.getItem('access_token')
            const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/v1/sessions`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify({
                    target_role: 'Professional Position',
                    job_description: ''
                })
            })

            if (!response.ok) {
                throw new Error('Failed to create session')
            }

            const data = await response.json()
            setSession(data)
            setMessages(data.chat_history || [])
        } catch (error) {
            console.error('Error creating session:', error)
            alert('Error al crear la sesión. Por favor, intenta de nuevo.')
        } finally {
            setIsLoading(false)
        }
    }

    const sendMessage = async () => {
        if (!inputMessage.trim() || !session || isSending) return

        const userMessage: Message = {
            id: `temp_${Date.now()}`,
            role: 'user',
            content: inputMessage,
            timestamp: new Date().toISOString()
        }

        // Agregar mensaje del usuario inmediatamente
        setMessages(prev => [...prev, userMessage])
        setInputMessage('')
        setIsSending(true)

        try {
            const token = localStorage.getItem('access_token')
            const response = await fetch(
                `${process.env.NEXT_PUBLIC_API_URL}/api/v1/sessions/${session.id}/chat`,
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `Bearer ${token}`
                    },
                    body: JSON.stringify({
                        message: inputMessage
                    })
                }
            )

            if (!response.ok) {
                throw new Error('Failed to send message')
            }

            const data = await response.json()

            // Agregar respuesta de la IA
            setMessages(prev => [...prev, data.message])

            // Actualizar CV data
            setSession(prev => prev ? {
                ...prev,
                cv_data: data.cv_data,
                status: data.is_complete ? 'completed' : prev.status
            } : null)

        } catch (error) {
            console.error('Error sending message:', error)
            alert('Error al enviar el mensaje. Por favor, intenta de nuevo.')
        } finally {
            setIsSending(false)
        }
    }

    const handleKeyPress = (e: React.KeyboardEvent) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault()
            sendMessage()
        }
    }

    if (isLoading) {
        return (
            <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 via-white to-purple-50">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-blue-600 mx-auto"></div>
                    <p className="mt-4 text-gray-600">Iniciando conversación...</p>
                </div>
            </div>
        )
    }

    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
            {/* Header */}
            <header className="bg-white border-b border-gray-200 sticky top-0 z-50 backdrop-blur-lg bg-white/90">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="flex justify-between items-center h-16">
                        <Link href="/dashboard" className="flex items-center space-x-2">
                            <svg className="h-6 w-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                            </svg>
                            <span className="text-gray-700 font-medium">Volver al Dashboard</span>
                        </Link>
                        <h1 className="text-xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                            CVForge - Crear CV con IA
                        </h1>
                    </div>
                </div>
            </header>

            {/* Main Content - Two Columns */}
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 h-[calc(100vh-120px)]">

                    {/* Left Column - Chat */}
                    <div className="bg-white rounded-xl shadow-lg border border-gray-200 flex flex-col overflow-hidden">
                        {/* Chat Header */}
                        <div className="px-6 py-4 border-b border-gray-200 bg-gradient-to-r from-blue-50 to-purple-50">
                            <h2 className="text-lg font-semibold text-gray-900">💬 Conversación con IA</h2>
                            <p className="text-sm text-gray-600 mt-1">Responde las preguntas para crear tu CV profesional</p>
                        </div>

                        {/* Messages */}
                        <div className="flex-1 overflow-y-auto p-6 space-y-4">
                            {messages.map((message, index) => (
                                <div
                                    key={message.id || index}
                                    className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                                >
                                    <div
                                        className={`max-w-[80%] rounded-lg px-4 py-3 ${message.role === 'user'
                                                ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white'
                                                : 'bg-gray-100 text-gray-900'
                                            }`}
                                    >
                                        <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                                        <p className={`text-xs mt-1 ${message.role === 'user' ? 'text-blue-100' : 'text-gray-500'
                                            }`}>
                                            {new Date(message.timestamp).toLocaleTimeString('es-ES', {
                                                hour: '2-digit',
                                                minute: '2-digit'
                                            })}
                                        </p>
                                    </div>
                                </div>
                            ))}
                            {isSending && (
                                <div className="flex justify-start">
                                    <div className="bg-gray-100 rounded-lg px-4 py-3">
                                        <div className="flex space-x-2">
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                                            <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                                        </div>
                                    </div>
                                </div>
                            )}
                            <div ref={messagesEndRef} />
                        </div>

                        {/* Input */}
                        <div className="p-4 border-t border-gray-200 bg-gray-50">
                            <div className="flex space-x-2">
                                <input
                                    type="text"
                                    value={inputMessage}
                                    onChange={(e) => setInputMessage(e.target.value)}
                                    onKeyPress={handleKeyPress}
                                    placeholder="Escribe tu respuesta..."
                                    className="flex-1 px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none"
                                    disabled={isSending}
                                />
                                <button
                                    onClick={sendMessage}
                                    disabled={!inputMessage.trim() || isSending}
                                    className="px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg font-medium hover:from-blue-700 hover:to-purple-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    <svg className="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                                    </svg>
                                </button>
                            </div>
                        </div>
                    </div>

                    {/* Right Column - CV Preview */}
                    <div className="bg-white rounded-xl shadow-lg border border-gray-200 overflow-hidden">
                        {/* Preview Header */}
                        <div className="px-6 py-4 border-b border-gray-200 bg-gradient-to-r from-purple-50 to-blue-50">
                            <h2 className="text-lg font-semibold text-gray-900">📄 Vista Previa del CV</h2>
                            <p className="text-sm text-gray-600 mt-1">Tu CV se actualiza en tiempo real</p>
                        </div>

                        {/* CV Content */}
                        <div className="p-6 overflow-y-auto h-[calc(100%-80px)]">
                            {session?.cv_data ? (
                                <div className="space-y-6">
                                    {/* Personal Info */}
                                    {session.cv_data.personal_info && Object.keys(session.cv_data.personal_info).length > 0 && (
                                        <div>
                                            <h3 className="text-lg font-bold text-gray-900 mb-3 pb-2 border-b-2 border-blue-600">
                                                Información Personal
                                            </h3>
                                            <div className="space-y-2">
                                                {session.cv_data.personal_info.name && (
                                                    <p className="text-2xl font-bold text-gray-900">{session.cv_data.personal_info.name}</p>
                                                )}
                                                {session.cv_data.personal_info.email && (
                                                    <p className="text-gray-700">📧 {session.cv_data.personal_info.email}</p>
                                                )}
                                                {session.cv_data.personal_info.phone && (
                                                    <p className="text-gray-700">📱 {session.cv_data.personal_info.phone}</p>
                                                )}
                                                {session.cv_data.personal_info.location && (
                                                    <p className="text-gray-700">📍 {session.cv_data.personal_info.location}</p>
                                                )}
                                            </div>
                                        </div>
                                    )}

                                    {/* Experience */}
                                    {session.cv_data.experience && session.cv_data.experience.length > 0 && (
                                        <div>
                                            <h3 className="text-lg font-bold text-gray-900 mb-3 pb-2 border-b-2 border-blue-600">
                                                Experiencia Laboral
                                            </h3>
                                            <div className="space-y-4">
                                                {session.cv_data.experience.map((exp, index) => (
                                                    <div key={index} className="pl-4 border-l-2 border-gray-300">
                                                        <p className="font-semibold text-gray-900">{exp.title || 'Puesto'}</p>
                                                        <p className="text-gray-700">{exp.company || 'Empresa'}</p>
                                                        {exp.start_date && (
                                                            <p className="text-sm text-gray-600">
                                                                {exp.start_date} - {exp.end_date || 'Presente'}
                                                            </p>
                                                        )}
                                                        {exp.description && (
                                                            <p className="text-gray-700 mt-2">{exp.description}</p>
                                                        )}
                                                    </div>
                                                ))}
                                            </div>
                                        </div>
                                    )}

                                    {/* Skills */}
                                    {session.cv_data.skills && session.cv_data.skills.length > 0 && (
                                        <div>
                                            <h3 className="text-lg font-bold text-gray-900 mb-3 pb-2 border-b-2 border-blue-600">
                                                Habilidades
                                            </h3>
                                            <div className="flex flex-wrap gap-2">
                                                {session.cv_data.skills.map((skill, index) => (
                                                    <span
                                                        key={index}
                                                        className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-medium"
                                                    >
                                                        {skill}
                                                    </span>
                                                ))}
                                            </div>
                                        </div>
                                    )}

                                    {/* Education */}
                                    {session.cv_data.education && session.cv_data.education.length > 0 && (
                                        <div>
                                            <h3 className="text-lg font-bold text-gray-900 mb-3 pb-2 border-b-2 border-blue-600">
                                                Educación
                                            </h3>
                                            <div className="space-y-3">
                                                {session.cv_data.education.map((edu, index) => (
                                                    <div key={index} className="pl-4 border-l-2 border-gray-300">
                                                        <p className="font-semibold text-gray-900">{edu.degree || 'Título'}</p>
                                                        <p className="text-gray-700">{edu.institution || 'Institución'}</p>
                                                        {edu.field && (
                                                            <p className="text-sm text-gray-600">{edu.field}</p>
                                                        )}
                                                    </div>
                                                ))}
                                            </div>
                                        </div>
                                    )}

                                    {/* Empty State */}
                                    {!session.cv_data.personal_info?.name &&
                                        !session.cv_data.experience?.length &&
                                        !session.cv_data.skills?.length && (
                                            <div className="text-center py-12">
                                                <svg className="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                                                </svg>
                                                <h3 className="mt-2 text-sm font-medium text-gray-900">Tu CV aparecerá aquí</h3>
                                                <p className="mt-1 text-sm text-gray-500">
                                                    Responde las preguntas del asistente para comenzar
                                                </p>
                                            </div>
                                        )}
                                </div>
                            ) : (
                                <div className="text-center py-12">
                                    <div className="animate-pulse">
                                        <div className="h-4 bg-gray-200 rounded w-3/4 mx-auto mb-4"></div>
                                        <div className="h-4 bg-gray-200 rounded w-1/2 mx-auto"></div>
                                    </div>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    )
}
