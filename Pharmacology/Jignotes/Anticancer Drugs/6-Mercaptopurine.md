---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1259
Date: 2026-09-18
Time: 19:11
video link:
---

# 6-Mercaptopurine

### Overview of 6-Mercaptopurine (6-MP)

6-Mercaptopurine (often abbreviated as 6-MP) is a potent antineoplastic agent and immunosuppressant that belongs to the class of [[antimetabolites]], specifically functioning as a purine antagonist. It is the thiol analog of hypoxanthine and was one of the first purine analogs proven to be beneficial in the treatment of neoplastic diseases. 

> [!warning] Diagram Alert
> Flowchart depicting the metabolic activation of 6-mercaptopurine, its inhibition of de novo purine synthesis, and the false incorporation of its nucleotides into DNA and RNA strands

### Mechanism of Action

6-Mercaptopurine exerts its cytotoxic effects by mimicking natural purines and disrupting critical cellular processes required for cell division and replication. Its mechanism involves multiple steps:
*   **Intracellular Conversion:** Inside the body, 6-Mercaptopurine is converted into its corresponding active monoribonucleotides.
*   **Enzyme Inhibition:** These active metabolites competitively inhibit the conversion of inosine monophosphate (IMP) into adenine nucleotides and guanine nucleotides, which are the essential building blocks for RNA and [[DNA]]. 
*   **Feedback Inhibition:** It produces a partial feedback inhibition on the *de novo* synthesis of the purine ring and blocks nucleotide interconversions.
*   **Nucleic Acid Dysfunction:** The fraudulent nucleotides synthesized from 6-MP get directly incorporated into newly forming RNA and DNA strands, rendering them dysfunctional and ultimately leading to [[cell death]]. 

*Note:* [[Azathioprine]], a widely used immunosuppressant drug, acts as a prodrug that exerts its pharmacological and cytotoxic effects only after it is metabolically converted into 6-Mercaptopurine in the body.

### Clinical Indications

6-Mercaptopurine and its derivatives are primarily used in the management of specific [[Xeroderma Pigmentosum#Malignancies|malignancies]] and autoimmune conditions.

| Clinical Condition | Role / Notes |
| :--- | :--- |
| **[[Acute Lymphoblastic Leukemia]] (ALL)** | Used principally in the maintenance of remission in ALL. |
| **[[Crohn Disease]]** | Both 6-MP and its prodrug analog, azathioprine, are highly beneficial in the long-term management of this [[inflammatory bowel disease]]. |
| **Immunosuppression** | Frequently utilized for broader [[immunosuppressive therapy]] (typically via azathioprine). |

### Pharmacogenomics and Adverse Effects

The metabolism of 6-Mercaptopurine is heavily reliant on specific enzymes, making pharmacogenomic testing a critical part of therapy to avoid severe toxicity. 

*   **Genetic Biomarkers:** The enzymes thiopurine methyltransferase (TPMT) and NUDT15 are responsible for metabolizing and detoxifying thiopurines. 
*   **Toxicity Risk:** Patients with genetic variants leading to deficient or altered activity in the TPMT gene or NUDT15 gene are at a remarkably high risk for severe, life-threatening toxicity. 
*   **Consequences of Toxicity:** Poor metabolizers can experience profound myelosuppression (severe suppression of bone marrow function) and have an increased risk of developing secondary cancers. 

**Key Adverse Effects of 6-MP:**
*   Bone marrow suppression (dose-limiting)
*   Hepatotoxicity 
*   Gastrointestinal disturbances
*   Risk of secondary malignancies

### ðŸ§  Mnemonic for 6-Mercaptopurine
Remember the **"6-MPs"**:
*   **M**imics **P**urines (thiol analog of hypoxanthine)
*   **M**aintenance phase of **P**ediatric leukemia (ALL)
*   **M**utated **P**roteins (TPMT and NUDT15 variants increase toxicity) 
*   **M**akes **P**olynucleotides dysfunctional (incorporates into DNA/RNA)
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
