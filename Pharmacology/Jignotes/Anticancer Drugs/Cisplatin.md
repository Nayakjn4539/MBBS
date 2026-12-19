---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1251
---

# Cisplatin

Cisplatin is a widely used antineoplastic agent belonging to the class of [[platinum coordination complexes]]. Although it is not a classic alkylating agent, its mechanism of action is highly analogous to that of [[alkylating agents]]. It is highly effective against a variety of solid tumors and has revolutionized the treatment of specific genitourinary cancers. 

> [!warning] Diagram Alert
> Flowchart illustrating the cellular entry, activation, and DNA cross-linking mechanism of Cisplatin leading to apoptosis

#### 1. Chemical Structure & Properties
*   **Structure:** It is a water-soluble, planar coordination complex containing a central platinum atom surrounded by two chlorine atoms and two ammonia groups.
*   **Cell Cycle Specificity:** It is classified as a cell cycle nonspecific drug, meaning it kills both resting and dividing cells, although proliferating cells are more susceptible to DNA damage.

#### 2. Mechanism of Action
*   **Cellular Entry & Activation:** After entering the target cell, the chloride ions dissociate in the low-chloride intracellular environment. 
*   **Reactive Complex Formation:** This leaves a highly reactive, positively charged platinum complex that reacts with water.
*   **DNA Binding:** The reactive intermediate binds covalently to [[DNA]], acting as a bifunctional alkylating-like agent. 
*   **Cross-linking:** It primarily causes intrastrand cross-links and interstrand cross-links between the N7 and O6 positions of adjacent guanine molecules.
*   **Cell Death:** The formation of these covalent metal adducts leads to local denaturation of the DNA double helix, inhibition of [[DNA replication]] and RNA transcription, ultimately resulting in [[apoptosis]] (programmed cell death).

#### 3. Therapeutic Indications
Cisplatin is predominantly used in the treatment of various solid tumors. It is often utilized as a backbone in numerous combination chemotherapy regimens. 
*   **Genitourinary Cancers:** Highly curative and foundational for testicular carcinoma, ovarian carcinoma, [[endometrial cancer]], and bladder cancer.
*   **Gastrointestinal Cancers:** Used in [[Alcohol - Acute and Chronic|esophageal cancer]], [[gastric cancer]], and anal cancer.
*   **Respiratory & Head/Neck:** Effectively treats small cell lung cancer, non-small cell lung cancer (often combined with [[paclitaxel]] or [[vinorelbine]]), and head and neck cancer.
*   **Others:** [[Breast cancer]].

#### 4. Pharmacokinetics & Administration
*   **Administration:** Given strictly via slow intravenous infusion or intravenous injection (typically 50-100 mg/mÂ² every 3-4 weeks).
*   **Distribution & Elimination:** It is highly bound to [[plasma proteins]] and is predominantly eliminated via the kidneys. 
*   **Dosage Adjustment:** Dose modification is mandatory in patients with renal impairment.

#### 5. Adverse Effects & Toxicity Profile
Cisplatin has a severe toxicity profile requiring meticulous patient monitoring and preventative protocols:

| Toxicity Category | Clinical Manifestations & Characteristics |
| :--- | :--- |
| **Nephrotoxicity** | Dose-limiting toxicity. Can lead to severe renal impairment or [[Acute renal failure\|renal failure]] if unmanaged. |
| **Gastrointestinal Toxicity** | Extremely high emetogenic potential. Causes profound nausea and vomiting. |
| **[[Ototoxicity]]** | Presents as [[tinnitus]] and high-frequency [[hearing loss]] (often irreversible). |
| **Neurotoxicity** | Causes peripheral sensory neuropathy and motor neuropathy. May worsen even after drug discontinuation and can be aggravated if combined with [[taxanes]]. |
| **Electrolyte Disturbances** | Causes renal wasting leading to [[hypokalemia]], [[hypocalcemia]], and [[hypomagnesemia]]. |
| **Hypersensitivity** | Risk of anaphylactic reactions or a shock-like state during intravenous infusion. |
| **Metabolic** | Can precipitate [[Gout and Hyperuricemia\|hyperuricemia]] secondary to rapid tumor cell breakdown. |
| **Hematological Toxicity** | Notably, it has relatively low myelotoxicity / myelosuppression compared to other traditional cytotoxic drugs. |

#### 6. Toxicity Management & Prevention
*   **For Nephrotoxicity:** Pre-treatment involves vigorous hydration via infusion of 1-2 Liters of normal saline before cisplatin administration, accompanied by forced diuresis (e.g., using [[mannitol]] or [[furosemide]]). The cytoprotective agent amifostine may also be used to mitigate renal damage.
*   **For Emesis:** Requires aggressive prophylactic antiemetic regimens combining 5-HT3 antagonists (e.g., [[ondansetron]], [[granisetron]]) along with [[aprepitant]] (an NK1 receptor antagonist) and [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[dexamethasone]]).

#### 7. Mechanisms of Resistance
Tumor cells may develop resistance to Cisplatin primarily through the loss or mutation of mismatch repair proteins, reducing the cell's ability to recognize platinum-DNA adducts and initiate apoptosis.

#### 8. Mnemonic for Cisplatin Toxicity and Features
**"CISPLATIN"**
*   **C** - **Cross-linking** of DNA (Intrastrand/Interstrand)
*   **I** - **Intravenous infusion** only
*   **S** - **Solid tumors** (Testicular, Ovarian, Bladder)
*   **P** - **Peripheral neuropathy**
*   **L** - **Low myelotoxicity**
*   **A** - **Anaphylactic reactions** & **Aprepitant** needed for severe emesis,
*   **T** - **Tinnitus** (Ototoxicity)
*   **I** - **Imbalance of electrolytes** (Hypomagnesemia, Hypokalemia)
*   **N** - **Nephrotoxicity** (Prevent with hydration & Amifostine)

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
