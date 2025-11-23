/**
 * CVForge TypeScript Type Definitions
 */

export interface CVSchema {
    version: string;
    personalInfo: PersonalInfo;
    professionalSummary: string;
    experience: Experience[];
    education: Education[];
    skills: Skills;
    projects?: Project[];
    metadata: Metadata;
}

export interface PersonalInfo {
    fullName: string;
    email: string;
    phone?: string;
    location?: string;
    linkedin?: string;
    portfolio?: string;
    github?: string;
}

export interface Experience {
    id: string;
    company: string;
    position: string;
    location?: string;
    startDate: string;
    endDate?: string;
    achievements: Achievement[];
}

export interface Achievement {
    text: string;
    metrics?: string[];
}

export interface Education {
    id: string;
    institution: string;
    degree: string;
    field?: string;
    graduationDate?: string;
    gpa?: string;
    honors?: string[];
}

export interface Skills {
    technical: string[];
    soft: string[];
    languages?: Language[];
    certifications?: Certification[];
}

export interface Language {
    name: string;
    proficiency: string;
}

export interface Certification {
    name: string;
    issuer: string;
    date?: string;
}

export interface Project {
    id: string;
    name: string;
    description: string;
    technologies: string[];
    link?: string;
}

export interface Metadata {
    targetRole: string;
    industry?: string;
    aiGeneratedSections: string[];
    lastUpdated: string;
}

export interface ChatMessage {
    role: 'system' | 'user' | 'assistant';
    content: string;
    timestamp: string;
}

export interface CVSession {
    id: string;
    userId: string;
    targetRole: string;
    jobDescription?: string;
    status: 'interviewing' | 'generating' | 'completed' | 'archived';
    createdAt: string;
    updatedAt: string;
    completedAt?: string;
}

export interface LoginResponse {
    access_token: string;
    token_type: string;
}

export interface User {
    id: string;
    email: string;
    full_name?: string;
    subscription_tier: 'free' | 'pro' | 'enterprise';
    created_at: string;
}

export interface ATSAnalysis {
    score: number;
    breakdown: {
        keyword_match: number;
        formatting: number;
        structure: number;
        achievements: number;
        length: number;
    };
    feedback: {
        strengths: string[];
        critical_issues: string[];
        improvements: string[];
    };
}
