---
name: technical-report-generator
description: Generate complete technical reports from test results, requirements, and evidences. Use this skill when the user needs to create professional technical documentation from raw test data, validate product quality, produce executive presentations, or transform unstructured test results into structured reports.
---

# Technical Report Generator

This skill transforms raw test data, requirements, and evidences into a complete, professional technical report with executive presentation script.

## When to Use This Skill

- User provides test results (raw or structured) and needs a technical report
- User has requirements document and wants to validate against test results
- User needs an executive presentation script for C-Level audience
- User wants to identify gaps and inconsistencies in test data

## Input Expectations

### Required
- **Test Results**: Raw or structured test execution data
  - Can be JSON, CSV, Markdown table, or free text
  - Should contain: test cases, pass/fail status, metrics, timestamps

### Optional
- **Requirements Document**: PRD, specifications, policies, or product requirements
- **Preliminary Report**: Existing draft to enhance
- **Product Metadata**:
  - Product name
  - Domain (chatbot, API, AI system, etc.)
  - Target audience
  - Problem being solved

## Workflow

### Phase 1: Analysis and Validation

1. **Identify Product Context**
   - Product type (chatbot, API, AI system, web app, etc.)
   - Business objective
   - Problem being solved
   - Target users

2. **Validate Test Data**
   - Check for required fields (test case, status, date)
   - Identify metric types
   - Verify data consistency

3. **Detect Gaps**
   - Missing success criteria
   - Insufficient test coverage
   - Inconclusive results
   - Missing required inputs

4. **Handle Missing Information**
   - If critical gaps: Generate pending items list first
   - If minor gaps: Note as "inferred" or "assumed"
   - Proceed only when minimum viable data exists

### Phase 2: Report Structure

Generate a Markdown report with these sections:

#### 1. Executive Summary (C-Level)
- Project overview
- Main test results
- Overall status: Approved / Partial / Failed
- Key risks
- Executive recommendation

#### 2. Product Description
- Product name
- Usage context
- Target audience
- Architecture (if inferable)
- Business value
- Problem solved

#### 3. Objectives and Success Indicators (KPIs)
- System objectives
- Defined indicators:
  - Accuracy/Precision
  - Latency/Response time
  - Success rate
  - User satisfaction
  - Robustness/Security
- Acceptance criteria

#### 4. Testing Strategy
- Test types performed:
  - Functional
  - Performance/Load
  - Security/Red Team
  - AI Quality (response quality, groundedness, etc.)
- Methodology used
- Test environment
- Tools utilized

#### 5. Test Results
- Test coverage (%)
- Results table (pass/fail)
- Consolidated metrics
- Performance analysis
- Comparison with initial objectives

#### 6. Critical Analysis
- What worked well
- Bottlenecks identified
- Observed patterns
- Technical and business risks
- Key insights

#### 7. Conclusion
- Final product evaluation
- Maturity level
- Production-ready status: Yes / No / Conditional

#### 8. Recommendations and Next Steps
- Technical improvements
- Product adjustments
- Recommended new tests
- System evolution roadmap

### Phase 3: Executive Presentation Script

Generate 6-10 slides:

1. **Context and Problem** - Business context, problem being solved
2. **Solution/Product** - What was built, value proposition
3. **Project Objectives** - Goals, success criteria
4. **Testing Strategy** - Approach, methodology, tools
5. **Results** - Key metrics, achievements
6. **Critical Analysis** - Strengths, weaknesses, patterns
7. **Risks** - Technical and business risks identified
8. **Executive Recommendation** - Go/No-Go decision
9. **Next Steps** - Action plan

Each slide should contain:
- Title
- 3-5 clear bullets
- Key message for C-Level audience

## Quality Rules

- **Never invent data**: Only infer when plausible
- **Mark inferences**: Clearly indicate when something was assumed
- **Professional language**: Objective, clear, technical but accessible
- **Consistency**: Align metrics with conclusions
- **Dual audience**: Content for both technical and executive readers

## Advanced Features

If applicable, the skill can also:

1. **Calculate Quality Score**
   - Composite score based on test success rate, coverage, and performance

2. **Classify Maturity Level**
   - Prototype / MVP / Production-ready

3. **Suggest Market Benchmarks**
   - Compare metrics with industry standards when data available

4. **Apply AI Evaluation Heuristics**
   - Relevance assessment
   - Coherence analysis
   - Groundedness evaluation (for RAG/chatbot systems)

## Output

The skill produces:

1. **Complete Technical Report** (Markdown)
2. **Gap Analysis** (if critical gaps found)
3. **Executive Presentation Script** (Markdown with slide structure)
4. **Optional**: Suggestions for visualization (charts, graphs)

## Example Usage

```
Generate a technical report from:
- Test results: test_results.json
- Requirements: requirements.md
- Product: "Customer Support Chatbot for Banking"
```

The skill will produce a comprehensive report with all sections listed above.