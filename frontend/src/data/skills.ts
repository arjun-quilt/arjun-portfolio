export interface SkillCategory {
  title: string;
  description: string;
  icon: string;
  skills: string[];
  color: string;
}

export const skillsData: SkillCategory[] = [
  {
    title: "Languages & Backend",
    description: "Building robust backend applications and service interfaces.",
    icon: "Code",
    skills: ["Python", "SQL", "FastAPI", "RESTful API Design", "Microservices", "HTML", "CSS"],
    color: "bg-indigo-50 border-indigo-100 text-indigo-700"
  },
  {
    title: "Data Engineering",
    description: "Designing dependable systems from ingestion and transformation to delivery.",
    icon: "Brain",
    skills: ["ETL/ELT Pipelines", "Data Lakes", "Data Warehousing", "Data Modelling", "Data Cleansing", "Data Transformation"],
    color: "bg-violet-50 border-violet-100 text-violet-700"
  },
  {
    title: "Big Data & Processing",
    description: "Processing and preparing data for analytics, AI, and production systems.",
    icon: "Workflow",
    skills: ["PySpark", "Pandas", "NumPy", "Data Extraction", "Data Manipulation", "GenAI API Integration"],
    color: "bg-emerald-50 border-emerald-100 text-emerald-700"
  },
  {
    title: "Databases & Warehouses",
    description: "Working with transactional, analytical, and vector data stores.",
    icon: "Server",
    skills: ["PostgreSQL", "MongoDB", "Snowflake", "BigQuery", "Pinecone"],
    color: "bg-sky-50 border-sky-100 text-sky-700"
  },
  {
    title: "Cloud & DevOps",
    description: "Deploying scalable, cloud-native data and application workloads.",
    icon: "Database",
    skills: ["Google Cloud Platform", "AWS", "Docker", "Serverless Architectures", "Cloud Storage", "Git"],
    color: "bg-amber-50 border-amber-100 text-amber-700"
  },
  {
    title: "Orchestration & Automation",
    description: "Automating reliable workflows and data collection.",
    icon: "Tool",
    skills: ["Prefect", "Web Scraping", "BeautifulSoup", "Requests", "Workflow Orchestration"],
    color: "bg-rose-50 border-rose-100 text-rose-700"
  }
];
