---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1302
---

# Gefitinib

### Gefitinib Overview

Gefitinib is an orally administered, first-generation tyrosine kinase inhibitor (TKI) that specifically targets the epidermal growth factor receptor (EGFR). It belongs to the broader class of anticancer drugs and is a cornerstone in the targeted therapy of specific epithelial cancers.

> [!warning] Diagram Alert
> flowchart showing the EGFR intracellular signaling cascade and the blockade of the kinase domain by gefitinib, leading to cancer cell apoptosis

### Mechanism of Action

*   **Target Binding:** Gefitinib binds directly to the intracellular kinase domain of the EGFR.
*   **Enzyme Inhibition:** By binding to this domain, it competitively inhibits the enzymatic function of the receptor tyrosine kinase, shutting down downstream intracellular signaling cascades (such as the Ras-MAPK and PI3K-Akt pathways) that drive cancer cell proliferation, tumor survival, and [[metastasis]].
*   **Mutation Dependence:** The drug is exceptionally effective in cancer cells that exhibit mutational activation of EGFR. The dependence of these cancer cells on this hyperactive signaling is referred to as "oncogene addiction".
*   **Specific Sensitizing Mutations:** The most common activating EGFR mutations targeted by gefitinib include:
    *   In-frame deletions in exon 19 (del 19).
    *   Leucine-to-arginine point mutations in exon 21 (L858R mutation).
    *   These alterations cause conformational changes leading to constitutive activation of the kinase, which gefitinib effectively blocks [i]. 

### Clinical Indications & Pharmacogenomics

*   **Primary Indication:** Gefitinib is primarily indicated for the treatment of advanced or metastatic non-small cell lung cancer (NSCLC) [i].
*   **[[Irinotecan#Pharmacogenomics|Pharmacogenomics]] and Targeted Therapy:** 
    *   Tumor sequencing to identify somatic variants is the standard of care before initiating therapy. 
    *   Patients whose tumors express the activating EGFR mutations (del 19 or L858R) display significantly increased clinical responses to gefitinib [i].
    *   *Contraindication:* Gefitinib is **not** indicated for patients whose tumors do not harbor these specific EGFR mutations, as it will lack efficacy [i].

### Resistance Mechanisms

Despite high initial response rates, disease progression eventually occurs in the majority of patients due to acquired resistance.

*   **The T790M Mutation:** The most common mechanism of resistance (occurring in approximately 50% to 60% of patients treated with first- or second-generation inhibitors) is the emergence of a secondary mutation in exon 20 known as the T790M mutation [i].
*   **Consequence:** This "gatekeeper" mutation alters the binding pocket, sterically hindering gefitinib from binding to the kinase domain.
*   **Clinical Management:** Patients who develop the T790M mutation are typically transitioned to a third-generation EGFR inhibitor such as osimertinib, which is specifically designed to target and overcome this resistant variant [i].

### Pharmacokinetics & Drug Interactions

*   **Administration:** Administered orally.
*   **Metabolism:** Gefitinib is extensively metabolized in the liver, predominantly acting as a substrate for the CYP3A4 isoenzyme.
*   **Drug Interactions:**
    *   **CYP3A4 inducers** (e.g., [[rifampin]], [[phenytoin]]) can lower plasma concentrations of gefitinib, potentially leading to therapeutic failure.
    *   **CYP3A4 inhibitors** (e.g., [[ketoconazole]], [[clarithromycin]]) can elevate plasma concentrations, increasing the risk of toxicity.
    *   **Gastric pH Modifiers:** The absorption of oral EGFR inhibitors can be decreased by elevated gastric pH. Concurrent use of [[proton pump inhibitors]] (PPIs), [[H2 receptor antagonists]], or antacids can reduce bioavailability and should be managed cautiously.

### Adverse Effects

Because EGFR is also expressed in normal epithelial tissues (such as the skin and gastrointestinal tract), its inhibition leads to a distinct side effect profile:
1.  **Dermatologic Toxicity:** Skin rash (often an acneiform or maculopapular rash) is highly common [i].
2.  **Gastrointestinal Toxicity:** [[Acute Diarrhoeal Diseases|Diarrhea]] and stomatitis [i].
3.  **Pulmonary Toxicity:** A rare but severe and potentially fatal complication is interstitial lung disease (ILD) or pneumonitis [i]. 
4.  **Hepatotoxicity:** Elevation in liver transaminases can occur, requiring periodic monitoring of [[liver function tests]].

### Summary Table: Gefitinib Profile

| Feature | Description |
| :--- | :--- |
| **Drug Class** | First-generation EGFR tyrosine kinase inhibitor |
| **Primary Indication** | NSCLC (with confirmed exon 19 deletion or L858R mutation) |
| **Metabolism** | Hepatic via CYP3A4 |
| **Resistance** | T790M mutation (requires switch to osimertinib) |
| **Key Toxicities** | Skin rash, diarrhea, stomatitis, interstitial lung disease |

### Mnemonic for Gefitinib

To remember the key high-yield facts for your pharmacology exams, use the mnemonic **GEFIT**:
*   **G** - **G**astrointestinal issues (diarrhea, stomatitis)
*   **E** - **E**GFR inhibitor (Targets del 19 and L858R mutation)
*   **F** - **F**irst-generation drug
*   **I** - **I**nterstitial lung disease (Rare but life-threatening side effect)
*   **T** - **T**790M mutation is the primary cause of resistance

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
