---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1276
---

# Docetaxel

**Docetaxel** is a highly potent, semi-synthetic chemotherapeutic agent belonging to the [[Taxanes]] family. It is broadly classified under Microtubule inhibitors and is widely used in the management of various solid [[Xeroderma Pigmentosum#Malignancies|malignancies]]. 

#### 1. Chemistry and Pharmacological Profile
*   **Origin:** It is derived via chemical modification (substitution of a side chain) of a precursor extracted from the needles of the yew tree.
*   **Potency:** It is the more potent sibling of [[Paclitaxel]] (the first member of the Taxanes family). 

#### 2. Mechanism of Action
Docetaxel exerts its cytotoxic effects by disrupting the normal functioning of the [[cytoskeleton]] during cell division:
*   **Target Binding:** It selectively binds to the beta-tubulin subunits of the [[microtubules]].
*   **Mitotic Arrest:** By binding to these structures, it acts as a mitotic spindle poison. It stabilizes the microtubules and prevents their physiological depolymerization.
*   **Cell Cycle Specificity:** Because it disrupts the mitotic spindle apparatus, it halts the cell cycle specifically in the **[[Cell Cycle|M phase]]** (mitosis), ultimately triggering [[apoptosis]] in rapidly dividing [[Molecualr Basis of Cancer\|cancer cells]].

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of taxanes binding to beta-tubulin, stabilizing microtubules, and causing M phase cell cycle arrest

#### 3. Therapeutic Indications
Docetaxel has a broad spectrum of antineoplastic activity and is highly efficacious against several solid tumors. Its primary clinical uses include:
*   **Prostate cancer**
*   **[[Breast cancer]]:** Frequently used as a backbone therapy, including combination regimens (e.g., with Pertuzumab and [[Trastuzumab]] for HER2-positive metastatic breast cancer).
*   **Gastrointestinal (GI) cancers**
*   **Non-small cell lung cancer (NSCLC)**

#### 4. Drug Comparisons: Docetaxel vs. Paclitaxel

| Feature | Docetaxel | Paclitaxel |
| :--- | :--- | :--- |
| **Origin** | Semi-synthetic side-chain substitution | Derived from Pacific/Himalayan yew precursor |
| **Potency** | Higher potency | Lower relative potency |
| **Receptor Target** | Beta-tubulin | Beta-tubulin |
| **Phase Arrest** | M phase | M phase |
| **Shared Toxicity Risks** | Myelosuppression, [[Hypersensitivity#Hypersensitivity Reactions\|Hypersensitivity reactions]] | Myelosuppression, Hypersensitivity reactions, Peripheral neuropathy |

#### 5. Adverse Effects and Precautions
As a Microtubule inhibitor, Docetaxel shares the common toxicities associated with this class of anticancer drugs:
*   **Myelosuppression:** Bone marrow depression is a major dose-limiting toxicity.
*   **Hypersensitivity reactions:** Can manifest as [[Common Respiratory symptoms#Dyspnea|dyspnea]], [[urticaria]], and [[Postural Hypotension\|hypotension]]. *Premedication with [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[Dexamethasone]]) is strictly required to prevent these severe allergic responses.*
*   **Gastrointestinal Toxicity:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Extravasation Risk:** It acts as a **vesicant**; severe tissue damage can occur if it leaks out of the vein during intravenous administration. **Intrathecal (IT) administration is strictly contraindicated and may result in death**.

#### 💡 Mnemonic for Docetaxel
Remember the word **DOCE** to recall its key features:
*   **D** – **D**ivision arrested in the **M phase** (mitotic spindle poison).
*   **O** – **O**ncology indications: Prostate, Breast, GI, and NSCLC.
*   **C** – **C**hange in side chain (Makes it different from Paclitaxel).
*   **E** – **E**xtremely potent (More potent than Paclitaxel).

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
