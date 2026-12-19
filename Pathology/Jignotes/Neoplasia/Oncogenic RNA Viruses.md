---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 239
---

# Oncogenic RNA Viruses

Oncogenic RNA viruses are primarily retroviruses that contain two identical strands of RNA and the unique enzyme [[reverse transcriptase]]. While the study of animal retroviruses has provided significant insights into the molecular basis of cancer, only a select few RNA viruses are firmly implicated in the pathogenesis of human cancers. 

#### Mechanism of RNA Viral Oncogenesis
The fundamental process by which an RNA virus transforms a host cell into a neoplastic cell involves the following sequential steps:
*   **Reverse Transcription:** Reverse transcriptase (an RNA-dependent DNA synthetase) utilizes the viral RNA as a template to synthesize a matching single strand of viral DNA.
*   **Double Strand Formation:** This single strand is then copied by a DNA-dependent DNA synthetase to form a double-stranded viral DNA, known as a provirus.
*   **Integration:** The provirus integrates into the [[DNA]] of the host cell genome. 
*   **Transformation:** This insertional mutagenesis or subsequent abnormal gene expression induces mutations and transforms the host target cell into a neoplastic cell.

> [!warning] Diagram Alert
> Flowchart showing the steps of RNA viral replication, reverse transcription, provirus formation, and integration into the host cell genome leading to neoplastic transformation

---

#### 1. Human T-Cell Leukemia Virus Type 1 (HTLV-1)
HTLV-1 is the only human retrovirus firmly established as a direct causative agent of cancer in humans. 

**Epidemiology and Transmission:**
*   **Associated Malignancy:** Adult T-cell leukemia/lymphoma (ATLL).
*   **Endemic Regions:** Japan, the Caribbean basin, South America, and parts of Africa. 
*   **Transmission:** Requires transfer of infected [[T cells]] via sexual intercourse, blood products, or breastfeeding.
*   **Clinical Course:** [[Leukemia]] develops in only 3% to 5% of infected individuals following a prolonged latent period of 40 to 60 years.
*   **Viral Tropism:** Demonstrates a highly specific tropism for CD4+ T cells, making this subset the major target for neoplastic transformation.

**Molecular Pathogenesis of HTLV-1:**
HTLV-1 does not contain a specific viral oncogene (v-onc) nor does it have a fixed site of insertion. Its oncogenesis is multifactorial:
*   **Unique Genomic Region (pX):** The HTLV-1 genome contains a unique region termed the pX region, which encodes for two essential viral oncoproteins: TAX protein and REX protein.
*   **Role of TAX Protein:** 
    *   Upregulates the expression of cellular genes controlling T-cell replication.
    *   Interacts with the transcription factor NF-κB, stimulating the production of [[Cytokines|cytokines]] (like interleukins) and their receptors in infected T cells. This establishes an autocrine pathway for rapid T-cell proliferation.
    *   Inactivates crucial [[tumor suppressor genes]], specifically CDKN2A/p16 and p53, removing brakes on the [[cell cycle]].
*   **Role of REX Protein:** Regulates viral protein production by altering mRNA expression.
*   **Clonal Evolution:** The initial proliferation of infected T cells is polyclonal. However, the rapidly dividing cells are at a higher risk of acquiring secondary mutations (due to TAX-mediated [[genomic instability]]), eventually culminating in the outgrowth of a monoclonal proliferation of leukemia cells.

---

#### 2. Hepatitis C Virus (HCV)
While [[Hepatitis C|HCV]] is a single-stranded RNA virus belonging to the Flaviviridae family, its mechanism of oncogenesis differs vastly from classic retroviruses.

**Epidemiology and Association:**
*   **Associated Malignancy:** [[Hepatocellular carcinoma]] (HCC). 
*   Epidemiologic data strongly supports that HCV (along with the DNA virus HBV) is involved in 70-80% of all hepatocellular carcinoma cases worldwide.

**Molecular Pathogenesis of HCV:**
Unlike HTLV-1, the HCV genome does not encode for specific viral oncoproteins and does not integrate into the host genome. The oncogenic effect is primarily indirect:
*   **Chronic Inflammation:** Persistent infection incites repetitive cycles of immunologically mediated chronic inflammation, hepatocyte degeneration, and [[cell death]].
*   **Regenerative Hyperplasia:** Continuous hepatocyte regeneration under the influence of various growth factors and cytokines (elaborated by activated immune cells) creates an environment prone to DNA damage and mutations.
*   **Immune Cell Activation:** Activated macrophages and immune cells produce factors like NF-κB that inhibit [[apoptosis]], permitting mutated hepatocytes to survive and proliferate.

---

#### Summary Table: Oncogenic RNA Viruses

| Virus | Host / Affected Cell | Associated Malignancy | Key Pathogenic Factor |
| :--- | :--- | :--- | :--- |
| **HTLV-1** | Humans / CD4+ T cells | Adult T-cell leukemia/lymphoma (ATLL) | TAX protein activating NF-κB and inactivating p53/p16 |
| **HCV** | Humans / Hepatocytes | Hepatocellular carcinoma (HCC) | [[Chronic inflammation]] and compensatory regenerative hyperplasia |

---

**Mnemonic to remember Oncogenic RNA Viruses & Malignancies:** 
**"HATCH"**
*   **H**TLV-1 causes **A**TLL
*   **H**CV causes **H**CC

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
---
