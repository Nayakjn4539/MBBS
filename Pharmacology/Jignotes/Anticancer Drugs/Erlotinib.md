---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1303
---
# Erlotinib

**Erlotinib** is an orally active, small-molecule targeted antineoplastic agent classified as a first-generation protein tyrosine kinase inhibitor (TKI). It is designed to selectively inhibit the growth of cancer cells that rely on specific growth factor receptor pathways.

#### Mechanism of Action
*   **Targeted Inhibition:** Erlotinib acts as a reversible, competitive inhibitor of the EGFR tyrosine kinase (Epidermal Growth Factor Receptor, also known as HER1).
*   **Binding Site:** It selectively binds to the intracellular ATP-binding site of the EGFR kinase domain. 
*   **Signal Blockade:** By blocking [[Adenosine Triphosphate|ATP]] binding, it prevents receptor autophosphorylation and the subsequent activation of downstream intracellular signaling cascades (such as the Ras/Raf/MEK/ERK and PI3K/Akt pathways) that drive cancer cell proliferation, survival, and metastasis.
*   **Mutation Sensitivity:** It is highly effective in cancers harboring specific activating EGFR mutations, most notably in-frame deletions in exon 19 (del 19) and the L858R missense mutation in exon 21.

> [!warning] Diagram Alert
> mechanism of action of erlotinib blocking egfr signaling pathways in cancer cells

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of Erlotinib requires careful consideration due to its significant variability and susceptibility to drug interactions.

| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Oral bioavailability is ~60%. It increases to nearly 100% when taken with high-fat meals, but administering with food is not recommended due to high variability. Peak plasma levels occur at 2 to 4 hours. |
| **Distribution** | Highly bound to plasma proteins (approximately 93%). |
| **Metabolism** | Extensively metabolized in the liver primarily by CYP3A4, and to a lesser extent by CYP1A2 and CYP1A1. |
| **Excretion** | Predominantly excreted via feces (biliary excretion) with <2% of unchanged drug found in urine. The elimination half-life is approximately 36 hours. |

#### Therapeutic Uses
Erlotinib is indicated for specific malignancies that express EGFR or possess activating mutations:
1.  **Non-small cell lung cancer (NSCLC):** 
    *   Used as a first-line therapy in patients with newly diagnosed metastatic or advanced NSCLC who have tested positive for specific EGFR mutations (exon 19 deletions or L858R).
    *   Used as maintenance or second-line/third-line therapy after the failure of platinum-based chemotherapy.
2.  **Pancreatic cancer:** 
    *   Approved for use in combination with [[gemcitabine]] for patients with locally advanced, unresectable, or metastatic pancreatic cancer.

#### Adverse Effects
Erlotinib is generally better tolerated than traditional cytotoxic chemotherapy, but it carries a distinct profile of targeted therapy-related toxicities:

*   **Common Effects:**
    *   Skin rash: An acneiform rash is extremely common (>20% of patients) and is sometimes considered a surrogate marker for drug efficacy.
    *   [[Acute Diarrhoeal Diseases|Diarrhea]], nausea, vomiting, and anorexia.
    *   Fatigue and [[Common Respiratory symptoms#Dyspnea|dyspnea]].
    *   Nail disorders (e.g., paronychia).
*   **Severe and Life-Threatening Effects:**
    *   *Pulmonary:* Fatal interstitial lung disease (0.7% to 2.5% incidence).
    *   *Hepatic:* Fatal hepatic failure, particularly in patients with baseline hepatic dysfunction.
    *   *Gastrointestinal:* Gastrointestinal perforation.
    *   *Ocular:* Corneal perforation or corneal ulceration.
    *   *Dermatologic:* Severe blistering skin reactions, including [[Stevens-Johnson syndrome]] (SJS) and [[toxic epidermal necrolysis]] (TEN).
    *   *Cardiovascular/Renal:* [[Acute renal failure|Renal failure]], arterial thrombosis, and microangiopathic hemolytic anemia.

#### Drug Interactions
*   **CYP450 Modulators:** Because it is a major CYP3A4 substrate, co-administration with strong CYP3A4 inhibitors (e.g., [[ketoconazole]], [[clarithromycin]]) increases Erlotinib levels and toxicity. Conversely, strong CYP3A4 inducers (e.g., [[rifampin]], [[phenytoin]]) decrease its efficacy.
*   **Smoking:** Tobacco smoke is a potent inducer of CYP1A2. Systemic exposure to Erlotinib is reduced by ~50% in smokers, potentially leading to subtherapeutic levels.
*   **Gastric pH Modifiers:** Erlotinib requires an acidic environment for optimal absorption. Concurrent use of [[proton pump inhibitors]] (PPIs), [[H2 receptor antagonists]], or antacids severely reduces its bioavailability and should be avoided or separated in time carefully.
*   **Warfarin:** Erlotinib can enhance the anticoagulant effect of warfarin, requiring diligent monitoring of the patient's INR and prothrombin time.

#### Mnemonic for Erlotinib
To easily remember the key features of Erlotinib, think of the word **ERLOTINIB**:
*   **E** - EGFR inhibitor
*   **R** - Rash (very common acneiform rash)
*   **L** - [[Cancer Epidemiology\|Lung cancer]] (NSCLC)
*   **O** - **O**ral administration
*   **T** - **T**hrombosis (arterial) & **T**oxicity (liver, lung)
*   **I** - **I**nterstitial lung disease
*   **N** - **N**o PPIs (requires acid for absorption)
*   **I** - **I**nteracts with CYP3A4 & CYP1A2 (smokers)
*   **B** - **B**elly issues (Diarrhea, Gastrointestinal perforation)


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
