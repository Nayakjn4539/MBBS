---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1250
---

# Platinum Coordination Complexes

Platinum Coordination Complexes are a class of cell-cycle nonspecific antineoplastic agents that function similarly to [[alkylating agents]]. They play a pivotal role in modern cancer chemotherapy, particularly for the treatment of various solid tumors. 

### Mechanism of Action
*   **Cellular Entry:** The drug enters the target cell where the chloride (or other leaving group) dissociates. 
*   **Activation:** This dissociation leaves a highly reactive, positively charged complex that interacts with water.
*   **DNA Binding:** The reactive complex binds covalently to [[DNA]], functioning analogously to alkylating agents. 
*   **Cross-linking:** It primarily causes **intrastrand cross-linking**, typically between the N7 and O6 positions of adjacent guanine molecules. 
*   **Cell Death:** The extensive cross-linking results in local denaturation of the DNA double helix, preventing [[DNA Replication|DNA synthesis]] and ultimately triggering [[apoptosis]]. 

> [!warning] Diagram Alert
> Mechanism of action showing a planar platinum complex entering the cell, losing chloride ions, and cross-linking adjacent guanine bases on a DNA strand

### Key Drugs in the Class
The three major Platinum Coordination Complexes used in clinical practice are [[Cisplatin]], [[Carboplatin]], and [[Oxaliplatin]].

#### 1. Cisplatin
*   **Structure:** A water-soluble planar coordination complex containing a central platinum atom surrounded by two chlorine atoms and two ammonia groups.
*   **Clinical Uses:** Revolutionized the curative treatment of Testicular cancer and [[Ovarian cancer]]. It is also the drug of choice for [[Carcinoma of Cervix|Cervical cancer]], Head and neck cancer, Esophageal cancer, [[Gastric cancer]], and [[Cancer Epidemiology\|Lung cancer]]. 
*   **Key Characteristics:** Highly emetogenic and notoriously toxic to the kidneys and ears. It notably has *low* myelotoxicity compared to its counterparts. 

#### 2. Carboplatin
*   **Clinical Uses:** Used for many of the same indications as Cisplatin (e.g., Ovarian cancer, Lung cancer), often serving as an alternative when patients cannot tolerate cisplatin-induced toxicities.
*   **Key Characteristics:** Has a much more favorable nephrotoxicity and neurotoxicity profile than Cisplatin, but it causes significantly greater myelosuppression. 

#### 3. Oxaliplatin
*   **Clinical Uses:** Primarily used in the treatment of Metastatic colorectal cancer and other gastrointestinal tumors. It is a core component of combination chemotherapy regimens such as the FOLFOX regimen (with [[5-Fluorouracil]] and Leucovorin) and the FOLFIRINOX regimen (with the addition of [[Irinotecan]]).
*   **Key Characteristics:** Bypasses many resistance mechanisms of Cisplatin but carries a unique risk of cold-induced Peripheral neuropathy. 

### Comparison of Platinum Coordination Complexes

| Drug | Primary Indications | Dose-Limiting / Major Toxicities |
| :--- | :--- | :--- |
| **Cisplatin** | Testicular cancer, Ovarian cancer, Lung cancer, Head and neck cancer, Cervical cancer | Nephrotoxicity, [[Ototoxicity]], Peripheral neuropathy, Severe Nausea and vomiting |
| **Carboplatin** | Ovarian cancer, Lung cancer | Myelosuppression (especially Thrombocytopenia) |
| **Oxaliplatin** | Metastatic colorectal cancer, Pancreatic cancer | Peripheral sensory neuropathy (triggered by cold) |

### Adverse Effects and Management
The toxicities of Platinum Coordination Complexes require strict protocols for prevention and management. 

*   **Nephrotoxicity:** 
    *   Most severe with Cisplatin. 
    *   *Management:* Requires strict regimens of aggressive intravenous hydration and diuresis prior to and during administration to prevent tubular damage. 
*   **Severe Nausea and vomiting:** 
    *   Cisplatin is one of the most highly emetogenic drugs in oncology. 
    *   *Management:* Pre-medication with [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]] (e.g., [[Ondansetron]]), often combined with [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[Dexamethasone]]) and [[NK1 receptor antagonists]] (e.g., [[Aprepitant]]) has revolutionized tolerance to this therapy.
*   **Ototoxicity:** 
    *   Presents as [[tinnitus]] and bilateral, irreversible hearing loss in the high-frequency range. 
    *   Most commonly associated with Cisplatin.
*   **Neurotoxicity:**
    *   Presents as [[Peripheral neuropathies]].
    *   Oxaliplatin famously causes an acute sensory neuropathy that is uniquely exacerbated by exposure to cold (e.g., drinking cold fluids, touching cold objects).
*   **Myelosuppression:**
    *   The dose-limiting toxicity for Carboplatin.
    *   Cisplatin is somewhat unique among traditional cytotoxic agents for having relatively low myelotoxicity.
*   **Other Effects:** [[Gout and Hyperuricemia|Hyperuricemia]] and anaphylactic reactions may also occur.

> **Mnemonic for Cisplatin Toxicities:**
> Think of **Cisplatin** acting as a **NO PUMP** in the body:
> **N** = **N**ephrotoxicity
> **O** = **O**totoxicity
> **PUMP** = **P**eripheral ne**U**ropathy, **M**assive **P**uking (Severe emesis)
> 
> *To distinguish Carboplatin's main side effect:*
> "**Carb**oplatin **Crush**es **Bones**" -> Bone marrow suppression (Myelosuppression).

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
