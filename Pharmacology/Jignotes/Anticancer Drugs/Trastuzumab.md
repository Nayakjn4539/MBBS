---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1305
---

# Trastuzumab

Trastuzumab is a recombinant humanized monoclonal antibody utilized as a targeted antineoplastic agent in the treatment of specific cancers. Based on monoclonal antibody nomenclature, the suffix "-zumab" signifies that the drug is humanized by inserting antigen-binding regions into a human IgG protein scaffold.

#### Mechanism of Action
Trastuzumab exerts its cytotoxic effects on cancer cells through multiple precise mechanisms:
*   **Target Binding:** It selectively binds to the extracellular domain of the HER2/neu receptor (also known as ErbB-2), which is a member of the epidermal growth factor receptor family.
*   **Signaling Inhibition:** By binding to the HER2 receptor, it prevents receptor dimerization and activation of downstream intracellular signaling cascades, specifically downregulating the PI3K/AKT pathway and the MAPK pathway. This leads to cell cycle arrest and decreased cellular proliferation.
*   **Immune System Activation:** The antibody binding tags the malignant cell for destruction by the host's immune system, a process known as antibody-dependent cellular cytotoxicity (ADCC).

> [!warning] Diagram Alert
> mechanism of action of trastuzumab binding to the her2 receptor and preventing intracellular signaling while inducing antibody dependent cellular cytotoxicity

#### Pharmacogenetics and Patient Selection
The use of Trastuzumab is a classic example of precision medicine and requires specific genetic or molecular criteria to be met before administration:
1.  **Receptor Overexpression:** The drug is *only* effective in patients whose tumor tissues overexpress the HER2 receptor (which occurs in roughly 20-30% of breast cancers). 
2.  **Companion Diagnostics:** Prior to therapy, tumor biopsy samples must be tested using standardized assays (such as [[immunohistochemistry]] or [[fluorescence in situ hybridization]]) to confirm HER2 amplification. Patients lacking this specific mutation/overexpression will not benefit from the drug but will still be exposed to its toxicities.

#### Clinical Indications
Trastuzumab is administered parenterally (via intravenous infusion) for the following malignancies:
*   **[[Breast Cancer]]:** Both as adjuvant therapy for early-stage breast cancer (HER2-positive) and as a primary treatment for metastatic breast cancer (HER2-positive). It is frequently combined with [[taxanes]] (such as [[paclitaxel]] or [[docetaxel]]).
*   **[[Gastric Cancer]]:** For the treatment of metastatic gastric adenocarcinoma or gastroesophageal junction adenocarcinoma that overexpresses the HER2 antigen.

#### Adverse Effects
Like many cytotoxic drugs and [[monoclonal antibodies]], Trastuzumab carries a risk of significant side effects. 

| System / Category | Specific Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Cardiovascular** | Cardiotoxicity, Congestive heart failure, Decreased left ventricular ejection fraction | Regular cardiac monitoring (e.g., via echocardiogram or MUGA scan) is mandatory before and during treatment. |
| **Immunological** | Infusion reactions, [[Anaphylaxis]] | Symptoms include chills, fever, nausea, vomiting, and pain, usually occurring during the first infusion. |
| **Respiratory** | Pulmonary toxicity, [[Acute respiratory distress syndrome]] | Can be severe and life-threatening; requires careful observation during administration. |

#### Drug Interactions
*   **Anthracyclines (e.g., [[Doxorubicin]], [[Daunorubicin]], [[Epirubicin]]):** Concurrent use of Trastuzumab with anthracyclines is strongly avoided because the combination significantly amplifies the risk of severe cardiotoxicity and myocardial damage. 

#### High-Yield Mnemonic

**The "Heart-2" (HER2) Rule for Trastuzumab:**
*   **H**ER2 receptor target.
*   **E**chocardiogram needed (monitor ejection fraction).
*   **R**ecombinant humanized antibody.
*   **2** main toxicities to remember: **T**oxicity to the heart (Cardiotoxicity) and **T**oxicity to the lungs (Pulmonary toxicity).
*(Also remember: "Trastu-**ZUMAB** zooms to the heart" to recall its major dose-limiting toxicity).*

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
