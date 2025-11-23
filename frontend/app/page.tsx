export default function Home() {
    return (
        <main className="min-h-screen flex flex-col items-center justify-center p-8 bg-gradient-to-br from-blue-50 to-purple-50">
            <div className="max-w-4xl text-center space-y-8">
                <h1 className="text-6xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                    CVForge
                </h1>
                <p className="text-2xl text-gray-700 font-medium">
                    Build your perfect CV through conversation with AI
                </p>
                <p className="text-lg text-gray-600 max-w-2xl mx-auto">
                    No more tedious forms. Just chat with our AI recruiter, and watch your
                    ATS-optimized CV build itself in real-time.
                </p>
                <div className="flex gap-4 justify-center pt-4">
                    <a
                        href="/dashboard"
                        className="px-8 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors"
                    >
                        Get Started
                    </a>
                    <a
                        href="/login"
                        className="px-8 py-3 border-2 border-blue-600 text-blue-600 rounded-lg font-medium hover:bg-blue-50 transition-colors"
                    >
                        Sign In
                    </a>
                </div>

                <div className="pt-12 grid grid-cols-1 md:grid-cols-3 gap-6 text-left">
                    <div className="p-6 bg-white rounded-lg shadow-sm">
                        <div className="text-3xl mb-2">💬</div>
                        <h3 className="font-semibold text-lg mb-2">Conversational</h3>
                        <p className="text-gray-600 text-sm">
                            Chat naturally with our AI recruiter. No forms, no hassle.
                        </p>
                    </div>
                    <div className="p-6 bg-white rounded-lg shadow-sm">
                        <div className="text-3xl mb-2">⚡</div>
                        <h3 className="font-semibold text-lg mb-2">Real-time Preview</h3>
                        <p className="text-gray-600 text-sm">
                            Watch your CV build itself as you chat. See changes instantly.
                        </p>
                    </div>
                    <div className="p-6 bg-white rounded-lg shadow-sm">
                        <div className="text-3xl mb-2">🎯</div>
                        <h3 className="font-semibold text-lg mb-2">ATS Optimized</h3>
                        <p className="text-gray-600 text-sm">
                            Get a score and feedback to pass Applicant Tracking Systems.
                        </p>
                    </div>
                </div>
            </div>
        </main>
    )
}
