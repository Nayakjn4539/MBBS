---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 217
---

# APC-gatekeeper of colonic neoplasia

### APC Gene: The Gatekeeper of Colonic Neoplasia

The APC gene (Adenomatous Polyposis Coli) is a classic tumor suppressor gene that plays a critical role in preventing uncontrolled cell growth in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. It is widely known as the "gatekeeper" of colonic neoplasia because its mutation or loss is the primary, initiating event ("first hit") that opens the gate for the development of [[colorectal carcinoma]].

#### Genomic Location and Basic Characteristics
*   **Location:** The APC gene is located on the long arm of chromosome 5 (specifically 5q21).
*   **Gene Type:** It is a tumor suppressor gene. 
*   **Knudson’s Two-Hit Hypothesis:** Both alleles of the APC gene must be mutated or lost for tumourigenesis to initiate.

#### Normal Physiological Function
The APC protein is a major component of the **WNT signaling pathway**, functioning primarily in the [[cytosol]].
*   In healthy cells, the APC protein binds to and forms a destruction complex with β-catenin (beta-catenin).
*   This complex promotes the degradation of β-catenin, keeping its intracellular levels critically low.
*   By destroying β-catenin, the APC protein prevents it from translocating into the [[nucleus]], thus keeping cell proliferation in check.

> [!warning] Diagram Alert
> Flowchart demonstrating the normal WNT signaling pathway with the APC destruction complex degrading beta-catenin versus the mutated state where beta-catenin accumulates and enters the nucleus

#### Pathogenesis of Neoplasia (The Mutated State)
When the APC gene is lost or mutated, its gatekeeper function fails, leading to a cascade of oncogenic events:
1.  **Loss of Destruction Complex:** The APC protein is defective and cannot bind to or degrade β-catenin.
2.  **Accumulation:** β-catenin accumulates in the cytosol.
3.  **Nuclear Translocation:** Excess β-catenin translocates into the nucleus.
4.  **Transcriptional Activation:** Inside the nucleus, β-catenin activates the transcription of growth-promoting genes, predominantly MYC and cyclin D1.
5.  **Cellular Proliferation:** This results in unregulated cell division, mucosal hyperplasia, and the formation of [[adenomatous polyps]].

#### Clinical and Pathological Associations

**1. Sporadic Colorectal Carcinoma**
*   Mutations in the APC gene are observed in approximately **80% of sporadic colon cancers**.
*   It acts as the essential first step in the adenoma-carcinoma sequence.

**2. Familial Adenomatous Polyposis (FAP)**
*   **Inheritance:** Autosomal dominant disorder.
*   **Mutation:** Patients inherit one mutated copy of the APC gene in their germline and acquire the second mutation somatically.
*   **Morphology:** Characterized by the presence of hundreds to thousands of adenomatous polyps (>100 polyps are required for diagnosis) lining the colonic mucosa.
*   **Prognosis:** Carries a 100% risk of progressing to colorectal carcinoma if a prophylactic colectomy is not performed.

#### The Adenoma-Carcinoma Sequence
The loss of the APC gene is the initiating "first hit" in the classic morphological and molecular evolution of [[colorectal cancer]]. The sequence of genetic alterations follows a specific stepwise progression:

1.  **Normal Mucosa ➔ Mucosa at Risk:** Loss or mutation of the APC gene (Chromosome 5q21) leads to hyperproliferative epithelium.
2.  **Early Adenoma ➔ Intermediate Adenoma:** Point mutation in the K-RAS gene (an oncogene).
3.  **Intermediate Adenoma ➔ Late Adenoma:** Deletion of the DCC gene (Deleted in Colorectal Cancer) on chromosome 18q.
4.  **Late Adenoma ➔ Carcinoma:** Loss or mutation of the p53 gene (tumor suppressor gene on chromosome 17p).

> **Mnemonic:** To remember the genetic sequence of Colorectal Carcinoma:
> **A**ll **K**ids **D**eserve **P**eace
> * **A** = **A**PC gene (1st hit)
> * **K** = **K**-RAS gene
> * **D** = **D**CC gene
> * **P** = **p**53 gene

#### Comparison: Normal vs. Mutated APC

| Feature | Normal APC Gene | Mutated/Lost APC Gene |
| :--- | :--- | :--- |
| **Status of β-catenin** | Bound and degraded in the cytosol | Accumulates and moves to the nucleus |
| **Target Genes (MYC, Cyclin D1)** | Transcriptionally inactive | Constitutively activated |
| **Cellular Effect** | Controlled, orderly cell turnover | Uncontrolled proliferation |
| **Morphologic Result** | Normal intestinal epithelium | Formation of adenomatous polyps |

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
