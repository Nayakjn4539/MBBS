---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1269
---

# Microtubule Damaging Agents

Microtubule damaging agents (also known as microtubule inhibitors or spindle poisons) are a major class of antineoplastic drugs that interfere with the dynamics of cellular [[microtubules]]. By disrupting normal microtubule function, these agents arrest cells in the metaphase of [[mitosis]], ultimately leading to cellular [[apoptosis]]. 

> [!warning] Diagram Alert
> flowchart showing the cell cycle and the specific action of vinca alkaloids inhibiting microtubule polymerization and taxanes preventing microtubule depolymerization at the m phase

#### Classification of Microtubule Inhibitors
These agents are broadly classified into two main categories based on their exact mechanism of action on the microtubule dynamics:
1. **[[Vinca Alkaloids]]**: Inhibit microtubule assembly (polymerization).
2. **[[Taxanes]]**: Inhibit microtubule disassembly (depolymerization).

---

### 1. Vinca Alkaloids
Derived from the periwinkle plant (*Catharanthus roseus*), these agents are cell-cycle specific, acting primarily on the M phase. 

#### Mechanism of Action
*   They bind specifically to **beta-tubulin**.
*   This binding blocks the polymerization of tubulin dimers into microtubules, arresting mitosis in metaphase and leading to [[cell death]].

#### Key Drugs and Clinical Profile

*   **[[Vincristine]] (VX)**
    *   **Uses:** Part of the R-CHOP regimen for [[lymphoma]]; heavily used for [[acute lymphoblastic leukemia]] (ALL) in children, [[Wilm's tumours|Wilms tumor]], Ewing soft-tissue sarcoma, and [[Hodgkin lymphoma]].
    *   **Adverse Effects:** 
        *   Highly neurotoxic, presenting as dose-limiting **[[Inherited Peripheral Neuropathy|peripheral neuropathy]]** (tingling, loss of reflexes) and autonomic neuropathy causing **[[constipation]]** and paralytic ileus.
        *   Crucially, it causes relatively **mild myelosuppression** compared to other chemotherapeutics.
        *   **Fatal if administered via the intrathecal route**. 

*   **[[Vinblastine]] (VBL)**
    *   **Uses:** Used with [[Bleomycins|bleomycin]] and [[cisplatin]] for metastatic testicular carcinoma; also treats systemic Hodgkin lymphoma and [[non-Hodgkin lymphoma]].
    *   **Adverse Effects:** 
        *   **Bone marrow suppression** (myelosuppression) is the primary dose-limiting toxicity. 
        *   Neurotoxicity and [[Alopecia Areata|alopecia]] are much less marked than with vincristine.
        *   Can cause syndrome of inappropriate antidiuretic hormone (SIADH).

*   **[[Vinorelbine]] (VRB)**
    *   **Uses:** Advanced non-small cell lung cancer (NSCLC) and advanced [[breast carcinoma]] or ovarian carcinoma.
    *   **Adverse Effects:** [[Neutropenia]] is the dose-limiting toxicity.

#### 💡 Mnemonic for Vinca Alkaloids Toxicity
*   **Vincristine** makes your nerves **crisp** $\rightarrow$ **Peripheral Neuropathy**
*   **Vinblastine** **blasts** your marrow $\rightarrow$ **Bone marrow suppression**

---

### 2. Taxanes
These are complex semi-synthetic antineoplastic agents originally identified from the needles of the yew tree species.

#### Mechanism of Action
*   Like vinca alkaloids, they bind to **beta-tubulin** but at a different site.
*   They act as **mitotic spindle poisons** by promoting and stabilizing microtubule assembly, actively preventing depolymerization. 
*   The overly stable, dysfunctional microtubules arrest the cell in mitosis.

#### Key Drugs and Clinical Profile

*   **[[Paclitaxel]]**
    *   **Uses:** Good activity against advanced [[ovarian cancer]], metastatic [[breast cancer]], and non-small cell lung cancer (often co-administered with cisplatin).
    *   **Adverse Effects:** 
        *   Myelosuppression, myalgia, peripheral neuropathy, and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
        *   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]**: The vehicle used (Cremophor) commonly triggers allergic responses (dyspnea, urticaria, hypotension). 
        *   *Premedication* with [[dexamethasone]], [[diphenhydramine]] (H1 blocker), and an H2 blocker is mandatory to prevent [[anaphylaxis]]. An albumin-bound paclitaxel formulation (nab-paclitaxel) is available which reduces this allergic risk.

*   **[[Docetaxel]]**
    *   **Uses:** More potent than paclitaxel; commonly used for prostate cancer, breast cancer, gastrointestinal (GI cancers), and non-small cell lung cancer.

---

### Comparison of Major Microtubule Inhibitors

| Feature | Vincristine | Vinblastine | Paclitaxel |
| :--- | :--- | :--- | :--- |
| **Origin** | Periwinkle plant | Periwinkle plant | Yew tree |
| **Mechanism** | Inhibits microtubule polymerization | Inhibits microtubule polymerization | Enhances microtubule polymerization (prevents disassembly) |
| **Primary Toxicity** | Peripheral neuropathy, Constipation | Bone marrow suppression | Myelosuppression, Hypersensitivity reactions, Peripheral neuropathy |
| **Premedication Needed?**| No | No | Yes ([[Topical and Systemic Corticosteroids\|corticosteroids]], antihistamines) |
| **Specific Contraindication**| Never administer intrathecally | Severe pre-existing myelosuppression | Severe baseline neutropenia |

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
