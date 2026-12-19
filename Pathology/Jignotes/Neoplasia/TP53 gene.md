---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 216
---

# TP53 Gene 

### Overview of the TP53 Gene
The TP53 gene is a critical tumor suppressor gene famously known as the **"Guardian of the Genome"** or the **"Molecular Policeman"**. It plays a central role in protecting cells against unregulated proliferation and the accumulation of genetic mutations.
*   **Location:** Small arm of chromosome 17 (17p13.1).
*   **Protein Product:** [[p53 protein]].
*   **Frequency in Cancer:** Loss-of-function mutations in the TP53 gene are the most common genetic alterations in human malignancies, observed in more than 50% of all cancers (especially carcinoma of the lung, colon carcinoma, and [[breast carcinoma]]).

---

### Normal Functions and Mechanism of Action
Under normal conditions, the p53 protein is continuously produced and rapidly degraded. However, when a cell experiences stress (such as [[hypoxia]] or DNA damage), p53 is activated and accumulates. Its primary role is to prevent the replication of cells with genetic damage.

The activated p53 protein functions as a transcription factor and exerts its protective effects through four main mechanisms:

1.  **Cell Cycle Arrest:** 
    *   p53 halts the cell cycle at the G1-S phase checkpoint. 
    *   This pause gives the cell time to repair its damaged DNA before it is replicated during the S phase.
2.  **DNA Repair:** 
    *   Activated p53 upregulates the transcription of DNA-repair genes to fix the genomic damage.
3.  **Apoptosis (Programmed Cell Death):** 
    *   If the DNA damage is too severe and cannot be repaired, p53 directs the cell to undergo [[apoptosis]].
    *   **Mechanism:** p53 upregulates BAX, a proapoptotic factor. BAX disrupts the anti-apoptotic protein Bcl2, leading to the leakage of [[cytochrome c]] from the [[mitochondria]] and subsequent activation of caspases.
4.  **Inhibition of Angiogenesis:** 
    *   Under normal circumstances, p53 increases the expression of anti-angiogenic factors such as thrombospondin-1, angiostatin, tumstatin, and endostatin.

> [!warning] Diagram Alert
> Flowchart illustrating the p53 pathway: DNA damage -> p53 activation -> G1-S arrest -> DNA repair (successful) -> cell cycle resumes OR DNA repair (unsuccessful) -> BAX activation -> apoptosis

---

### Role of TP53 in Neoplasia
Malignant transformation requires the inactivation of the protective mechanisms governed by p53.

*   **Knudson's Two-Hit Hypothesis:** For a tumor to form, both copies (alleles) of the TP53 gene must be inactivated (biallelic loss-of-function).
*   **Consequences of p53 Loss:**
    *   DNA damage remains unrepaired.
    *   Mutations rapidly accumulate in dividing cells, leading to [[genomic instability]].
    *   Loss of anti-angiogenic factors allows for uninhibited [[angiogenesis]], facilitating tumor growth and [[metastasis]].
*   **Clinical Significance in Treatment:** 
    *   Standard [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] and [[Breast - Radiotherapy|radiotherapy]] work by inducing severe DNA damage, which normally triggers p53-mediated apoptosis. 
    *   Therefore, tumors with normal (wild-type) p53 respond much better to these treatments. Tumors harboring p53 mutations are relatively resistant to standard cancer therapies (e.g., anaplastic Wilms tumor).

### Viral Inactivation of p53
Even without a direct genetic mutation, the p53 protein can be rendered dysfunctional by oncogenic DNA viruses. These viruses produce oncoproteins that bind to and degrade p53, effectively removing the "brakes" on cellular proliferation.
*   **Human Papillomavirus (HPV):** The E6 protein from high-risk [[Human Papilloma Virus|HPV]] types binds to p53 and enhances its degradation, preventing apoptosis and allowing cells to become immortalized.
*   **Other Viruses:** Proteins from other oncogenic viruses, such as the Hepatitis B virus (HBxAg), can also interfere with p53 function.

---

### Li-Fraumeni Syndrome
[[TP53 gene#Li-Fraumeni Syndrome|Li-Fraumeni syndrome]] is a rare, inherited autosomal dominant disorder caused by a germline mutation in one allele of the TP53 gene. 

*   **Pathogenesis:** Since all cells in the patient's body already carry one mutated copy of TP53 (the "first hit"), acquiring a somatic mutation in the remaining normal allele (the "second hit") is statistically highly probable. 
*   **Clinical Presentation:** Patients have a massively increased risk (often 10,000-fold) of developing multiple, diverse primary cancers at a very young age.

> **Mnemonic:** Remember the **4 B's** of Li-Fraumeni Syndrome to recall the most commonly associated cancers:
> *   **B**one cancer ([[osteosarcoma]])
> *   **B**reast cancer
> *   **B**lood cancer ([[leukemia]])
> *   **B**rain cancer

---

### Table: Wild-Type p53 vs. Mutated p53

| Feature | Wild-Type p53 (Normal) | Mutated/Inactivated p53 (Neoplasia) |
| :--- | :--- | :--- |
| **Response to DNA Damage** | Cell cycle arrest at G1-S phase | Cell cycle continues unchecked |
| **DNA Repair** | Active and efficient | Defective, leading to mutation accumulation |
| **Apoptotic Pathway** | Triggers apoptosis if repair fails (via BAX) | Failure to undergo apoptosis; cell survives |
| **Angiogenesis** | Inhibited (via thrombospondin-1, endostatin) | Promoted (loss of inhibition) |
| **Therapeutic Response** | Sensitive to radiotherapy and chemotherapy | Resistant to radiotherapy and chemotherapy |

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
