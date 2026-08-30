export interface Experience {
  id: string;
  period: string;
  company: string;
  role: string;
  startMonth: string;
  endMonth: string;
  ongoing: boolean;
  bullets: string[];
}

export const experienceData: Experience[] = [
  {
    id: "1",
    period: "2026-Present",
    company: "Quantiphi Analytics Solutions · Bengaluru, India",
    role: "Software Developer II",
    startMonth: "Nov 2025",
    endMonth: "Present",
    ongoing: true,
    bullets: [
      "Built and integrated multimodal AI agents with Google Agent Development Kit for structured and unstructured enterprise workflows.",
      "Developed Python and FastAPI microservices across monolithic and microservice architectures.",
      "Designed scalable REST APIs for service-to-service and downstream analytics data exchange.",
      "Partnered with platform and ML teams to improve production performance, reliability, and extensibility."
    ]
  },
  {
    id: "2",
    period: "2023-2025",
    company: "Quilt.AI · Singapore (Remote)",
    role: "Software Engineer",
    startMonth: "Oct 2023",
    endMonth: "Oct 2025",
    ongoing: false,
    bullets: [
      "Ingested, processed, and indexed 10M+ records in Pinecone for GenAI-enabled analytics and similarity search.",
      "Implemented serverless data processing architectures on GCP to reduce operational overhead and improve cost efficiency.",
      "Designed backend systems and REST APIs powering analytics dashboards and internal data platforms.",
      "Built a GIF conversion microservice and integrated third-party GenAI APIs with monitoring and performance tuning."
    ]
  },
  {
    id: "3",
    period: "2022-2023",
    company: "Yuvabe · India",
    role: "Data Engineer",
    startMonth: "Oct 2022",
    endMonth: "Oct 2023",
    ongoing: false,
    bullets: [
      "Built and managed ETL/ELT pipelines for dependable ingestion, transformation, and delivery to analytics and ML platforms.",
      "Architected cloud data lakes and warehouses on GCP with strong data quality, consistency, and availability practices.",
      "Automated workflows with Prefect to improve observability, reliability, and pipeline performance.",
      "Developed reusable scraping pipelines for static and dynamic sites with anti-bot handling and cloud/API delivery."
    ]
  }
];
