---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 191
---
# Biological DMARDs Non-TNF inhibitors

### Overview of Non-TNF Inhibitor Biological DMARDs
Biological Disease-Modifying Antirheumatic Drugs (Biological DMARDs) are genetically engineered protein molecules that target specific components of the immune system to reduce inflammation and halt joint destruction in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA). While Tumor Necrosis Factor (TNF) inhibitors are often the first-line biologics, non-TNF inhibitors target other crucial cytokines or immune cells and are typically reserved for patients who have an inadequate response or intolerance to conventional synthetic DMARDs (like [[Methotrexate]]) or [[Immunosuppressants|TNF inhibitors]].

> [!warning] Diagram Alert
> Flowchart showing the stepwise treatment algorithm for Rheumatoid Arthritis: Conventional synthetic DMARDs -> TNF-alpha inhibitors -> Non-TNF biologic DMARDs or JAK inhibitors

### Classification of Non-TNF Biological DMARDs

| Drug Class | Prototype Drug(s) | Primary Target |
| :--- | :--- | :--- |
| **B-Cell Depleting Agents** | [[Rituximab]] | CD20 antigen on B-cells |
| **T-Cell Costimulation Blockers** | Abatacept | CD80 and CD86 on APCs |
| **IL-6 Receptor Antagonists** | Tocilizumab | Interleukin-6 receptor |
| **IL-1 Receptor Antagonists** | Anakinra | Interleukin-1 receptor |

---

### Detailed Pharmacology

#### 1. B-Cell Depleting Agents
**Rituximab**
*   **Nature**: A chimeric monoclonal antibody.
*   **Mechanism of Action**:
    *   Binds specifically to the **CD20 antigen** expressed on the surface of normal and malignant [[B-lymphocytes]].
    *   Leads to the profound depletion of circulating B-cells via three main mechanisms:
        1.  Antibody-dependent cellular cytotoxicity (ADCC).
        2.  Complement-dependent cytotoxicity (CDC).
        3.  Transmembrane signaling inducing direct [[apoptosis]].
*   **Pharmacokinetics**: Administered via slow intravenous infusion. Often given as two infusions separated by 2 weeks, with clinical effects lasting for 6 months or more.
*   **Adverse Effects**:
    *   **Infusion reactions**: Common during the first infusion (fever, chills, urticaria, pruritus, dyspnea, hypotension). *Pre-treatment with [[Topical and Systemic Corticosteroids|corticosteroids]] and antihistaminics is heavily advised to dampen the reaction.*
    *   **Infections**: Increased risk of severe opportunistic infections, including reactivation of Hepatitis B virus.
    *   **Hematological**: Late-onset [[neutropenia]].
*   **Indications**:
    *   Refractory Rheumatoid Arthritis (often synergistic when combined with Methotrexate).
    *   B-cell lymphoma, [[Non-Hodgkin lymphoma]], [[Chronic Lymphocytic Leukemia]].

#### 2. T-Cell Costimulation Blockers
**Abatacept**
*   **Mechanism of Action**:
    *   For full T-cell activation, two signals are required: Signal 1 (MHC-antigen binding to the T-cell receptor) and Signal 2 (Costimulation).
    *   Abatacept acts as a competitive inhibitor of the costimulatory signal. It binds tightly to **CD80 and CD86** molecules on the surface of [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).
    *   This prevents CD80/CD86 from binding to the **CD28** receptor on [[T Cells|T-cells]], aborting the second signal required for T-cell activation and thereby reducing the release of inflammatory cytokines.
*   **Adverse Effects**: Increased susceptibility to respiratory infections, headache, and nausea. It can cause an exacerbation of Chronic Obstructive Pulmonary Disease (COPD).

#### 3. Interleukin-6 (IL-6) Receptor Antagonists
**Tocilizumab**
*   **Mechanism of Action**:
    *   A humanized monoclonal antibody that specifically binds to both soluble and membrane-bound **Interleukin-6 receptors**.
    *   By blocking the binding of Interleukin-6 (a potent pro-inflammatory cytokine involved in T-cell activation, hepatic acute-phase protein synthesis, and osteoclast activation), it dramatically breaks the inflammatory cascade.
*   **Adverse Effects**:
    *   Elevated liver transaminases ([[Alcohol Toxicity|hepatotoxicity]]).
    *   [[Hyperlipidemia|Dyslipidemia]] (increased [[Low Density Lipoprotein|Low-density lipoprotein]] and cholesterol).
    *   Hematological abnormalities (such as neutropenia and [[Drug Induced Thrombocytopenia|thrombocytopenia]]).
    *   Increased overall infection risk.

#### 4. Interleukin-1 (IL-1) Antagonists
**Anakinra**
*   **Nature**: A recombinant, non-glycosylated form of the human IL-1 receptor antagonist (IL-1Ra).
*   **Mechanism of Action**:
    *   Competitively blocks the biologic activity of Interleukin-1 alpha and Interleukin-1 beta by binding to the **Interleukin-1 type I receptor**.
    *   This prevents IL-1 from inducing cartilage degradation and bone resorption in the joints.
*   **Adverse Effects**: Injection site reactions (erythema, itching) and increased risk of infections.
*   **Clinical Note**: Generally considered less efficacious than other biologics for RA and is rarely used as a first-line biologic choice.

---

### Addendum: Targeted Synthetic DMARDs (JAK Inhibitors)
*Though technically small-molecule synthetic drugs rather than true biologics, they are often discussed alongside biological DMARDs as advanced targeted therapies.*

**Tofacitinib, Baricitinib, Upadacitinib**
*   **Mechanism of Action**:
    *   These are orally active **Janus kinase (JAK) inhibitors** (specifically targeting JAK-1, JAK-3, etc.).
    *   They interfere with the intracellular **JAK-STAT signaling pathway**, which is responsible for transcribing the DNA for various inflammatory cytokines.
    *   By blocking this pathway, the production of multiple pro-inflammatory mediators is simultaneously halted.
*   **Adverse Effects**:
    *   Headache, insomnia, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
    *   [[Cardiovascular Diseases\|Hypertension]], [[Definition and Classification of Anemia|anemia]], and neutropenia.
    *   High risk of opportunistic infections (e.g., flaring of latent [[Tuberculosis]] and [[HSV Infection|Herpes Zoster]]).
    *   Liver damage and altered lipid profiles.

---

### Memory Aid
**Mnemonic to remember the Non-TNF Biologics used in Rheumatoid Arthritis:**
**"A RAT"**
*   **A**batacept (T-cell costimulation blocker)
*   **R**ituximab (B-cell depleter)
*   **A**nakinra (IL-1 antagonist)
*   **T**ocilizumab (IL-6 antagonist)


---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
