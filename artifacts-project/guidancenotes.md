# How to Process Documents at Scale with LLMs - Video Notes

## Video Information
- **Title**: How to Process Documents at Scale with LLMs
- **URL**: https://www.youtube.com/watch?v=t6r4U0SlnPc&t=5s
- **Speakers**: Shreya Shankar and Hamel Husain from Parlance Labs
- **Date**: December 2025
- **Course Reference**: AI Evals Course starting Jan 27, 2026

## Key Topics Covered

### 1. Document Processing at Scale Challenge
- Traditional data processing systems struggle with unstructured documents (PDFs, reports, transcripts, emails)
- Large Language Models (LLMs) enable semantic data processing through natural language instructions
- Familiar data processing operators (map, reduce, filter) can be powered by LLMs instead of code

### 2. Semantic Data Processing Pipeline
- **Map Operations**: Apply LLM prompts to individual documents for extraction or transformation
- **Filter Operations**: Remove documents that don't meet specified criteria
- **Reduce Operations**: Process document groups collectively for summarization
- **Resolve Operations**: Perform entity resolution and canonicalization across documents

### 3. Real-World Use Case: Public Defenders
- Processing legal documents and case files at scale
- Extracting relevant information from unstructured legal texts
- Automating document analysis workflows

### 4. Three Main Challenges ("Gulfs")

#### Gulf of Comprehension (User ↔ Data)
- Documents contain too much information for humans to fully process
- LLMs introduce unpredictable mistakes or misinterpretations
- Users struggle to track patterns across complex datasets

#### Gulf of Specification (User ↔ LLM Pipeline)
- Users must discover their true intent before expressing it as operations
- Difficulty in translating observations about data patterns into effective LLM prompts
- Challenge of expressing complex analytical goals through natural language

#### Gulf of Generalization (Data ↔ LLM Pipeline)
- LLMs may fail to generalize correctly to actual data
- Struggles with long documents or complex operations requiring multi-element reasoning
- Need for task decomposition into multiple LLM calls

### 5. DocWrangler Solution
- Mixed-initiative IDE for semantic data processing
- Three key features to address the gulfs:

#### In-Situ User Notes
- Allows users to inspect, annotate, and track observations across documents
- Creates persistent, searchable record of insights
- Helps track patterns across complex datasets

#### LLM-Assisted Prompt Refinement
- Transforms user notes into improved operations
- AI analyzes pipeline, documents, outputs, and user notes
- Suggests more effective prompts through conversational interface

#### LLM-Assisted Operation Decomposition
- Identifies when operations are too complex for LLM processing
- Suggests breaking complex tasks into manageable steps
- Automatically restructures pipelines for better accuracy

### 6. Practical Workflow Example

#### Medical Transcript Analysis
- **Goal**: Analyze patient discomfort levels during doctor visits
- **Pipeline**: 
  1. Extract discomfort information from each transcript
  2. Resolve similar themes across documents
  3. Generate summary reports by theme

#### Key Insights from Implementation
- Users develop systematic strategies for analysis tasks
- Transform open-ended operations into classifiers for easier validation
- Use intentionally vague prompts to learn about data patterns
- Employ epistemic actions to gather information about possibilities

### 7. Technical Implementation
- Built on DocETL framework for semantic data processing
- Declarative framework with natural language prompts and output schemas
- Documents represented as JSON collections for flexible handling
- Jinja templates enable referencing specific document fields

### 8. Evaluation and Results
- Think-aloud study with 10 participants across different domains
- Public deployment with 1,500+ recorded sessions
- Users develop systematic strategies for semantic data processing
- Demonstrated effectiveness across diverse document types

### 9. Best Practices and Recommendations

#### Pipeline Design
- Start with small samples before processing entire datasets
- Use iterative refinement based on intermediate outputs
- Maintain observability of transformation logic at each step
- Cache intermediate results for efficient re-computation

#### Prompt Engineering
- Focus on behavioral aspects rather than surface-level features
- Include specific examples in prompts for better alignment
- Use user notes to capture patterns and insights
- Leverage AI assistance for prompt improvement

#### Validation Strategies
- Employ both individual output validation and aggregate pattern analysis
- Use spreadsheet-style viewers for efficient data inspection
- Implement search and filtering capabilities for large datasets
- Maintain detailed documentation of pipeline decisions

### 10. Future Implications
- Semantic data processing has potential to revolutionize unstructured data analysis
- Need for better interfaces supporting iterative development and refinement
- Importance of mixed-initiative approaches preserving user agency
- Growing importance of evaluation systems for AI applications

## Key Takeaways
1. **Start Small**: Begin with sample documents to validate approach before scaling
2. **Iterate Often**: Use inspection phase to understand and improve pipeline performance
3. **Document Insights**: Maintain persistent notes about patterns and observations
4. **Decompose Complex Tasks**: Break down operations that exceed LLM capabilities
5. **Validate Continuously**: Implement both individual and aggregate validation strategies
6. **Leverage AI Assistance**: Use AI-powered tools for prompt refinement and operation decomposition

## Additional Resources
- DocETL open-source framework: https://github.com/docetl/docetl
- DocWrangler playground: https://docetl.org/playground
- Parlance Labs: https://parlance-labs.com/
- AI Evals Course: https://maven.com/parlance-labs/evals

---
*Notes compiled from video content and related research papers on semantic data processing with LLMs*
