---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 249
---

# Molecular Diagnostics and Cytogenetics of Cancers

### Applications of Molecular Diagnostics and Cytogenetics in Cancer

The application of [[Beta Thalassemia#Molecular Pathology|molecular pathology]] and cytogenetics has revolutionized the field of oncology, transitioning the diagnostic paradigm from pure morphological assessment to precision medicine based on molecular targets. 

#### 1. Diagnosis of Malignant Neoplasms
While histology remains the gold standard, molecular methods are indispensable in specific scenarios:
*   **Distinguishing Benign from Malignant:** Differentiating polyclonal reactive proliferations from monoclonal neoplastic proliferations. For example, [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) can evaluate T-cell receptor gene rearrangements or immunoglobulin gene rearrangements to confirm monoclonality in [[Lymphoma|lymphomas]].
*   **Categorization of Undifferentiated Tumors:** Identifying specific chromosomal translocations is highly diagnostic. For example, using [[PCR]] or FISH to detect the **t(11;22)** translocation confirms the diagnosis of [[Ewing sarcoma]] among other morphologically similar small round blue cell tumors.

#### 2. Prognosis of Malignant Neoplasms
Specific genetic alterations carry strong prognostic implications, allowing clinicians to stratify patient risk:
*   **N-MYC gene amplification:** Detected via [[fluorescence in situ hybridization]] (FISH) or PCR, its presence in [[neuroblastoma]] portends a very poor prognosis.
*   **HER2/neu amplification:** Evaluated in [[breast cancer]] and gastric carcinoma; indicates an aggressive tumor but identifies patients eligible for targeted anti-HER2 therapy (e.g., [[trastuzumab]]).
*   **TP53 mutations:** Portend a highly aggressive course and poor response to standard chemotherapy in acute leukemias and solid tumors.

#### 3. Detection of Minimal Residual Disease (MRD)
Highly sensitive molecular assays can detect minute amounts of circulating tumor cells or tumor DNA remaining after therapy:
*   **Real-time PCR:** Method of choice to monitor minimal residual disease in [[chronic myeloid leukemia]] (CML) by quantifying the BCR-ABL fusion transcript.

#### 4. Diagnosis of Hereditary Predisposition to Cancer
Screening for germline mutations in patients with a strong family history of cancer allows for early intervention, heightened surveillance, or prophylactic surgeries:
*   **BRCA1 and BRCA2 genes:** Associated with familial [[breast carcinoma]] and ovarian carcinoma.
*   **RET proto-oncogene:** Mutations warrant prophylactic thyroidectomy to prevent medullary thyroid carcinoma in [[Multiple Endocrine Neoplasia type 2]] (MEN 2).
*   **APC gene:** Associated with [[familial adenomatous polyposis]] (FAP).

#### 5. Therapeutic Decision Making (Targeted Therapy)
The most rapidly expanding role of molecular diagnostics is identifying "actionable" genetic lesions for targeted therapies:
*   **[[Malignant Melanoma|BRAF V600E mutation]]:** Present in various cancers (e.g., [[melanoma]], [[hairy cell leukemia]], papillary thyroid carcinoma); dictates the use of BRAF inhibitors.
*   **Microsatellite instability (MSI):** Detection of mismatch repair defects identifies tumors highly responsive to immune checkpoint inhibitors, regardless of the cancer's tissue of origin.
*   **EGFR mutations and ALK fusion genes:** Guide the use of specific tyrosine kinase inhibitors in lung adenocarcinoma.

***Mnemonic*** to remember applications of molecular diagnostics: **DPT-HM**
*   **D**iagnosis of tumors
*   **P**rognosis determination
*   **T**herapeutic decision making (Targeted therapy)
*   **H**ereditary predisposition screening
*   **M**inimal residual disease tracking

---

### Core Molecular and Cytogenetic Techniques

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of DNA extraction, Polymerase Chain Reaction (PCR) amplification, and Fluorescence in situ hybridization (FISH) mapping on chromosomes in tumor tissue analysis

#### Polymerase Chain Reaction (PCR)
*   **Principle:** Exponential amplification of a specific target DNA sequence or RNA sequence (using reverse transcriptase PCR).
*   **Utility:** Extremely sensitive for detecting point mutations, translocations (via fusion transcripts), and analyzing clonal gene rearrangements in [[lymphoid neoplasms]].

#### Fluorescence In Situ Hybridization (FISH)
*   **Principle:** Utilizes fluorescently labeled nucleic acid probes that bind to specific target sequences on chromosomes within intact cells.
*   **Utility:** Ideal for detecting numeric [[chromosomal abnormalities]] (aneuploidy), gene amplifications (e.g., HER2), and structural translocations (using break-apart or dual-fusion probes) without needing dividing cells.

#### DNA Microarrays
*   **Principle:** Allows simultaneous analysis of thousands of genes on a silicon chip.
*   **Utility:** 
    *   **Single nucleotide polymorphism (SNP) arrays:** Allow high-resolution mapping of copy number changes (deletions or amplifications) genome-wide.
    *   **Expression profiling:** Measures mRNA expression to create a molecular portrait of cancer, predicting origin, metastatic potential, and drug responsiveness (e.g., commercial gene signatures for breast cancer).

#### Next-Generation Sequencing (NGS)
*   **Principle:** Massively parallel sequencing capable of deciphering millions of DNA strands simultaneously.
*   **Targeted Sequencing:** Focuses on a panel of hundreds of key cancer genes to identify actionable driver mutations deeply and cost-effectively.
*   **Whole-Exome Sequencing (WES):** Sequences all protein-encoding exons (roughly 1.5% of the genome).
*   **Mutational Signature Calling:** Algorithms detect overall patterns of mutations pointing to environmental exposures (e.g., UV light) or defective [[DNA repair mechanisms]] (e.g., microsatellite instability).

#### Liquid Biopsies
*   A non-invasive, emerging diagnostic frontier. 
*   Involves detecting circulating tumor DNA (ctDNA), circulating tumor cells (CTCs), or exosomes (membrane vesicles shed by tumors) directly from the patient's blood to diagnose mutations, monitor therapy response, and identify emerging drug-resistance mutations without repeating an invasive tissue biopsy.

---

### Common Cytogenetic Abnormalities in Hematological Malignancies and Sarcomas

Certain translocations are pathognomonic for specific neoplasms and are routinely tested for via cytogenetics, FISH, or PCR.

| Neoplasm | Cytogenetic Abnormality | Involved Genes |
| :--- | :--- | :--- |
| Chronic Myeloid Leukemia (CML) | t(9;22) | [[Chronic Myeloid Leukemia\|BCR-ABL]] (Philadelphia chromosome) |
| [[Burkitt Lymphoma]] | t(8;14) | c-MYC and Ig Heavy Chain |
| [[Follicular Lymphoma]] | t(14;18) | BCL-2 and Ig Heavy Chain |
| [[Mantle Cell Lymphoma]] | t(11;14) | Cyclin D1 and Ig Heavy Chain |
| Acute Promyelocytic Leukemia (AML M3) | t(15;17) | PML-RARA |
| Ewing Sarcoma | t(11;22) | EWS-FLI1 |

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
