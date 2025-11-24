from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      
    allow_credentials=True,
    allow_methods=["*"],      
    allow_headers=["*"],
)

from pydantic import BaseModel
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # allow all origins
    allow_credentials=True,
    allow_methods=["*"],      # allow GET, POST, OPTIONS, etc.
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

# -----------------------------
# 200–300 WORD ANSWERS
# -----------------------------
knowledge = {
    "v100": [
        """The NVIDIA Tesla V100 is one of the most influential GPUs ever designed for AI, HPC, and deep learning workloads. 
Built on the Volta architecture, it introduced Tensor Cores for the first time, enabling massive acceleration for matrix and tensor 
operations—critical components in neural network training. With 5120 CUDA cores, 640 Tensor Cores, and remarkable FP16, FP32, and FP64 
performance, the V100 is capable of handling some of the world’s most computationally expensive tasks. It includes HBM2 memory with 
900 GB/s bandwidth, allowing extremely fast data access, which is essential for training large models such as transformers, CNNs, and 
LSTMs. The GPU also supports NVLink, which provides high-speed GPU-to-GPU communication, making multi-GPU systems significantly more 
efficient. Due to its high performance and stability, the Tesla V100 became a standard component in data centers, research labs, and 
supercomputers around the world. It has been used in scientific simulations, DNA sequencing, weather modeling, natural language 
processing, and large-scale AI training. Many organizations rely on the V100 for cloud AI infrastructure due to its consistent 
performance across long workloads. Even though newer GPUs like A100 and H100 have been released, the V100 continues to be widely used 
because of its reliability and strong performance across a broad range of computational tasks.""",

        """The NVIDIA Tesla V100 GPU is a powerhouse accelerator that transformed the AI and scientific computing industries with its 
Volta architecture. Designed specifically for heavy computational loads, the V100 offers tremendous performance through its 5120 CUDA 
cores and specialized Tensor Cores that deliver exceptional throughput for deep learning operations. One of the standout features is 
its use of high-bandwidth HBM2 memory, which allows rapid movement of data between memory and compute units, essential for training large 
neural networks. With a memory bandwidth of 900 GB/s, it can handle enormous datasets and complex simulations. The V100's NVLink 
technology enables high-speed communication between multiple GPUs, supporting scalable multi-GPU systems used in supercomputing. 
Its ability to deliver outstanding FP16, FP32, and FP64 performance makes it ideal for AI researchers, engineers, and scientists who 
work on modeling, analytics, and simulation-heavy projects. Tesla V100 GPUs are also extensively used in cloud platforms like AWS, 
Google Cloud, and Azure, catering to high-performance AI training and inference. Over the years, the V100 has powered innovations in 
healthcare, autonomous systems, physics simulations, and large-scale analytics. Even though successors like A100 exist, the V100 remains 
a respected industry standard due to its balanced architecture and dependable performance."""
    ],

    "a100": [
        """The NVIDIA A100 GPU, built on the Ampere architecture, is considered one of the most advanced accelerators ever created for 
AI, deep learning, and HPC workloads. It introduces Multi-Instance GPU (MIG) technology, allowing a single GPU to be divided into multiple 
smaller GPUs, each capable of running independent workloads. This feature is extremely valuable in cloud and enterprise environments 
because it maximizes GPU utilization. The A100 includes TensorFloat-32 (TF32) and sparse acceleration, boosting deep learning training 
performance significantly compared to previous GPUs. It uses HBM2e memory with exceptionally high bandwidth, making it ideal for processing 
massive datasets. With improved Tensor Cores, the A100 accelerates training and inference for models such as BERT, GPT, CNNs, RNNs, and 
graph neural networks. The A100 is widely adopted in data centers, providing unparalleled flexibility and performance for tasks like 
scientific simulations, financial modeling, weather forecasting, and analytics. Its NVLink connectivity allows high-speed communication 
between GPUs, enabling large supercomputing clusters. Many AI labs and research institutions prefer the A100 because it handles massive 
parallel workloads with ease while reducing overall training time. The A100 is considered the backbone of modern AI infrastructure and 
remains essential for companies working on next-generation machine learning and data science applications.""",

        """The NVIDIA A100 GPU continues to redefine high-performance computing with its remarkable architecture and computational 
capabilities. Designed to accelerate AI, data analytics, and HPC, it introduces several advancements that significantly enhance 
versatility and performance. One of its most notable features is Multi-Instance GPU (MIG), which allows the GPU to be partitioned into 
separate units, enabling multiple users or services to run workloads simultaneously. This is incredibly useful for cloud providers and 
multi-tenant data centers. The A100 also features enhanced Tensor Cores, which support TF32 and FP16 precision formats that accelerate 
deep learning training without compromising accuracy. The GPU uses high-bandwidth HBM2e memory, making it ideal for workloads involving 
large datasets. It is commonly used in supercomputing, AI training, robotics, and predictive modeling. Organizations rely on the A100 to 
power complex neural networks, simulations, and large-scale parallel workloads. Its support for NVLink enables efficient multi-GPU 
communication for enterprise-level systems. The NVIDIA A100 remains one of the most flexible and powerful accelerators in the world, 
supporting research labs, scientific communities, and enterprise AI deployments with exceptional reliability."""
    ],

    "gpu": [
        """A Graphics Processing Unit (GPU) is a specialized processor designed to perform parallel operations at extremely high speed. 
While a CPU is optimized for sequential tasks, a GPU can process thousands of operations simultaneously, making it ideal for deep 
learning, scientific computation, gaming, and visualization. Modern GPUs are equipped with thousands of cores that allow them to handle 
large datasets efficiently. They play a major role in fields such as autonomous driving, medical imaging, financial forecasting, and 
cryptography. GPUs accelerate neural network training significantly by performing rapid matrix and tensor calculations. Their ability to 
speed up deep learning models has enabled breakthroughs in natural language processing, image recognition, and video analysis. Cloud 
platforms like AWS, Google Cloud, and Azure use GPUs to offer users scalable computing resources. GPUs continue to evolve with advanced 
architectures, specialized cores, and high-memory bandwidth technologies. Their role in AI and scientific research continues to expand 
as models become more complex, requiring powerful parallel computation resources.""",

        """GPUs, or Graphics Processing Units, have become essential components in modern computing due to their ability to handle large 
volumes of parallel computations. Originally designed for image rendering and gaming, GPUs today power some of the world’s most advanced 
technologies, including artificial intelligence, big data processing, and real-time simulations. Their architecture—composed of thousands 
of small, efficient cores—allows them to process mathematical operations much faster than traditional CPUs for certain workloads. This 
capability makes GPUs critical for training neural networks, analyzing scientific datasets, and performing physics simulations. They are 
also widely used in autonomous driving systems, robotics, medical analysis, and even cryptocurrency mining. Many cloud computing providers 
offer GPU-accelerated servers that support enterprise-scale AI development. As applications grow more complex, GPUs will remain a crucial 
component for accelerating computation and enabling cutting-edge innovations across industries."""
    ]
}

def detect_topic(q: str):
    q = q.lower()

    if "v100" in q:
        return "v100"
    if "a100" in q:
        return "a100"
    if "gpu" in q:
        return "gpu"
    if "nvidia" in q:
        return "nvidia"

    return None


# -----------------------------
# POST /ask endpoint
# -----------------------------
@app.post("/ask")
async def ask(question: Question):
    topic = detect_topic(question.question)

    if topic is None:
        return {"answer": "Sorry, I don't recognize that topic."}

    answer = random.choice(knowledge[topic])
    return {"answer": answer}









