export interface Project {
  id: string;
  category: string;
  title: string;
  thumbnail: string;
  fallbackThumbnail?: string;
  description: string;
  technologies: string[];
  links: { label: string; url: string }[];
  screenshots: string[];
  fallbackScreenshots?: string[];
}

const githubProfile = "https://github.com/arjun-quilt";
const linkedInProfile = "https://www.linkedin.com/in/arjun-manikandan";

export const projectsData: Project[] = [
  {
    id: "1",
    category: "AI & Data Platform",
    title: "Sphere Platform",
    thumbnail: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?q=80&w=900&auto=format&fit=crop",
    description: "An AI-powered workflow platform that indexed more than 10 million records in Pinecone for large-scale similarity search and GenAI-enabled analytics. The platform combines scalable FastAPI and MongoDB services with monitored data pipelines and a reusable GIF conversion microservice.",
    technologies: ["Python", "FastAPI", "MongoDB", "Pinecone", "GCP", "GenAI APIs"],
    links: [
      { label: "GitHub Profile", url: githubProfile },
      { label: "LinkedIn", url: linkedInProfile }
    ],
    screenshots: []
  },
  {
    id: "2",
    category: "Generative AI & Backend",
    title: "Social Meaning",
    thumbnail: "https://images.unsplash.com/photo-1556761175-b413da4baf72?q=80&w=900&auto=format&fit=crop",
    description: "An application backend that integrates both Gemini and OpenAI APIs to power AI-driven social-content understanding. The service provides a backend foundation for interpreting social meaning through a unified API-driven workflow.",
    technologies: ["Python", "Gemini API", "OpenAI API", "REST APIs", "Backend Development", "Prompt Engineering"],
    links: [
      { label: "GitHub Profile", url: githubProfile },
      { label: "LinkedIn", url: linkedInProfile }
    ],
    screenshots: []
  },
  {
    id: "3",
    category: "Machine Learning & Data Engineering",
    title: "Multimodal ML Pipeline for Beauty Product Insights",
    thumbnail: "https://images.unsplash.com/photo-1596462502278-27bfdc403348?q=80&w=900&auto=format&fit=crop",
    description: "A machine learning pipeline for beauty-product data that combines image and object detection with sentiment analysis. It brings visual and text-based signals together to identify product trends and support consumer-insight analysis.",
    technologies: ["Python", "Computer Vision", "Object Detection", "Sentiment Analysis", "NLP", "Data Pipelines"],
    links: [
      { label: "GitHub Profile", url: githubProfile },
      { label: "LinkedIn", url: linkedInProfile }
    ],
    screenshots: []
  },
  {
    id: "4",
    category: "Data Engineering",
    title: "Web Scraping Automation Suite",
    thumbnail: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?q=80&w=900&auto=format&fit=crop",
    description: "A reusable ETL scraping suite for static and dynamic websites. It automates extraction, transformation, and delivery to REST APIs, GCP Cloud Storage, and relational databases, with anti-bot handling strategies that improve reliability and reuse.",
    technologies: ["Python", "BeautifulSoup", "Requests", "REST APIs", "GCP Cloud Storage", "SQL"],
    links: [
      { label: "GitHub Profile", url: githubProfile },
      { label: "LinkedIn", url: linkedInProfile }
    ],
    screenshots: []
  }
];
