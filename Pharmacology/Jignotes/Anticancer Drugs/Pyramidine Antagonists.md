---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1263
---
# Pyramidine Antagonists

### Pyrimidine Antagonists

Pyrimidine antagonists are a major subclass of [[antimetabolites]] used in cancer chemotherapy. They are structurally similar to endogenous pyrimidines (cytosine, thymine, and uracil) and act as fraudulent substrates in vital biochemical pathways. Because they primarily interfere with [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]], they are cell cycle-specific drugs that exhibit maximal cytotoxicity during the S-phase of the [[cell cycle]]. 

#### Core Drugs in the Class
The primary agents in this category include:
1.  **[[5-Fluorouracil]] (5-FU)**
2.  **Capecitabine**
3.  **[[Cytarabine]] (Ara-C)**
4.  **[[Gemcitabine]]**

---

### 1. 5-Fluorouracil (5-FU)
5-Fluorouracil is a fluorinated analogue of uracil. 

*   **Mechanism of Action:** 
    *   Upon entry into the target cell, 5-FU is converted to its active metabolite, 5-fluorodeoxyuridine monophosphate (5-FdUMP). 
    *   5-FdUMP forms a covalently bound ternary complex with the enzyme thymidylate synthetase and the cofactor N5,N10-methylene tetrahydrofolate.
    *   This complex competitively inhibits thymidylate synthetase, blocking the conversion of deoxyuridine monophosphate (dUMP) to deoxythymidine monophosphate (dTMP).
    *   The resulting depletion of thymidine halts DNA synthesis and arrests cell growth (thymineless death). 
*   **Therapeutic Uses:** 
    *   Widely used in the treatment of [[colorectal cancer]] (frequently combined with folinic acid/leucovorin to enhance the inhibition of thymidylate synthase). 
    *   Also indicated for anal cancer, [[breast cancer]], and topically for superficial skin cancers.
*   **Adverse Effects:** 
    *   Myelosuppression (especially [[neutropenia]]), nausea, and vomiting.
    *   Mucositis and severe [[Epidemiology & control of acute diarrheal disease|diarrhea]].
    *   Hand and foot syndrome (palmar-plantar erythrodysesthesia) presenting as bright red discoloration, which can be partially prevented by giving [[Vitamin B6]].

> [!warning] Diagram Alert
> mechanism of 5-fluorouracil inhibiting thymidylate synthetase and blocking dna synthesis

---

### 2. Capecitabine
*   **Mechanism of Action:** 
    *   Capecitabine is an orally administered prodrug of 5-Fluorouracil. 
    *   It undergoes a series of enzymatic conversions, with the final step (catalyzed by thymidine phosphorylase) occurring preferentially within tumor cells, thus generating higher concentrations of 5-FU directly in the tumor microenvironment. 
*   **Therapeutic Uses:** 
    *   First-line and adjuvant therapy for metastatic colorectal cancer.
    *   Metastatic breast cancer that is resistant to [[paclitaxel]] or anthracyclines.
*   **Adverse Effects:** 
    *   Similar to 5-FU, but highly associated with prominent Hand and foot syndrome.
    *   Gastrointestinal toxicity including significant diarrhea.

---

### 3. Cytarabine (Cytosine Arabinoside, Ara-C)
*   **Mechanism of Action:** 
    *   An analogue of cytidine that requires intracellular phosphorylation into its active triphosphate form (cytarabine triphosphate). 
    *   It competitively inhibits [[DNA polymerase]], and its incorporation into the growing DNA strand leads to chain termination and impaired DNA repair.
*   **Therapeutic Uses:** 
    *   Highly effective in hematological malignancies, primarily [[acute myeloid leukemia]] (AML). 
    *   Often used in the "7+3 induction regimen" combined with an anthracycline like [[daunorubicin]] or [[idarubicin]].
*   **Adverse Effects:** 
    *   Severe bone marrow suppression (leukopenia, thrombocytopenia).
    *   **Cerebellar toxicity**: Presents with ataxia and dysarthria (usually at high doses).

---

### 4. Gemcitabine
*   **Mechanism of Action:** 
    *   A difluorinated analogue of deoxycytidine (dFdC). 
    *   After intracellular phosphorylation, it inhibits ribonucleotide reductase, reducing the cellular pool of naturally occurring deoxynucleotide triphosphates (dNTPs).
    *   It incorporates into DNA, leading to DNA chain termination and [[apoptosis]].
*   **Therapeutic Uses:** 
    *   Drug of choice for advanced pancreatic cancer.
    *   Also used for non-small cell lung cancer (NSCLC), bladder cancer, and [[ovarian cancer]].
*   **Adverse Effects:** 
    *   Myelosuppression, flu-like symptoms (fever, asthenia), and mild [[Alcohol Toxicity|hepatotoxicity]]. 

---

### Summary Table: Pyrimidine Antagonists 

| **Drug** | **Primary Mechanism of Action** | **Key Indications** | **Notable/Specific Toxicities** |
| :--- | :--- | :--- | :--- |
| **5-Fluorouracil** | Inhibits thymidylate synthetase (blocks dTMP synthesis) | Colorectal cancer, Breast cancer | Hand and foot syndrome, Mucositis |
| **Capecitabine** | Oral prodrug of 5-FU; tumor-selective activation | Metastatic colorectal cancer, Breast cancer | Severe Hand and foot syndrome |
| **Cytarabine** | Inhibits DNA polymerase; causes chain termination | Acute myeloid leukemia (AML) | Cerebellar toxicity (ataxia, dysarthria) |
| **Gemcitabine** | Inhibits ribonucleotide reductase; DNA chain termination | Pancreatic cancer, Bladder cancer | Flu-like syndrome, Myelosuppression |

---

### 🧠 **Mnemonics for Quick Recall**

**1. For Remembering the Core Drugs:**
*   ***"5 Crazy Cats Gather"*** 
    *   **5** = 5-Fluorouracil
    *   **C** = Capecitabine
    *   **C** = Cytarabine
    *   **G** = Gemcitabine

**2. For High-Yield Adverse Effects:**
*   ***"5 F's of 5-FU & Capecitabine"***
    *   **5-F**luorouracil causes **F**oot and hand syndrome (treat/prevent with vitamin B6).
*   ***"C for C"*** 
    *   **C**ytarabine = **C**erebellar toxicity (ataxia, slurred speech). 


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
