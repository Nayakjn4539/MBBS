---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1274
---

# Taxanes

## Overview
Taxanes are a potent class of antineoplastic agents categorized as microtubule inhibitors. Initially derived from the needles and bark of the Pacific yew tree or the Himalayan yew species, these drugs have become a cornerstone in the treatment of various solid tumors. The most prominent members of this family are [[paclitaxel]] and [[docetaxel]].

> [!warning] Diagram Alert
> visual flowchart of the cell cycle highlighting the M phase where taxanes exert their mitotic spindle poisoning effect

## Mechanism of Action
*   **Target Binding:** Taxanes selectively bind to the beta-tubulin subunit of [[microtubules]].
*   **Mitotic Arrest:** They act as mitotic spindle poisons. By stabilizing the microtubule polymer and preventing its normal, necessary depolymerization, they effectively block the formation of a functional mitotic spindle.
*   **Cell Cycle Specificity:** Because they interfere with the mechanics of cell division, they are cell cycle-specific drugs that halt dividing cells predominantly in the [[Cell Cycle|M phase]] (mitosis).
*   **Apoptosis:** The prolonged mitotic arrest eventually triggers cellular [[apoptosis]] in rapidly proliferating [[Molecualr Basis of Cancer|cancer cells]].

## Pharmacokinetics
*   **Administration:** Administered via intravenous infusion. For example, paclitaxel is typically infused over 3 hours and repeated in 3-week cycles.
*   **Metabolism:** Extensively metabolized in the liver by the cytochrome P450 system (hepatic microsomal enzymes, specifically CYP2C8 and CYP3A4). 
*   **Excretion:** Primarily excreted through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] via feces.
*   **Clinical Adjustments:** Doses must be reduced in patients with liver dysfunction. Plasma drug levels can be significantly altered by the concurrent use of enzyme inducers or enzyme inhibitors.

## Key Drugs in the Taxane Family

| Drug | Origin & Characteristics | Primary Clinical Indications |
| :--- | :--- | :--- |
| **Paclitaxel** | The first member of the family; originally isolated from the Pacific yew tree. | Advanced [[ovarian cancer]], metastatic [[breast cancer]], and non-small cell lung cancer (often utilized synergistically with [[cisplatin]]). |
| **Docetaxel** | A semisynthetic analogue created via side-chain substitution; recognized as more potent than paclitaxel. | Prostate cancer, breast cancer, gastrointestinal cancers, and non-small cell lung cancer. |

## Formulation Challenges and Premedication Protocols
Conventional formulations of paclitaxel require a specific lipid-based vehicle (like Cremophor EL) to remain soluble, which is highly allergenic.

*   **Premedication Protocol:** To prevent severe and potentially fatal [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] (dyspnea, urticaria, hypotension), patients *must* be pretreated with a combination of:
    1.  [[Dexamethasone]] (a corticosteroid)
    2.  [[Diphenhydramine]] (an H1 receptor antagonist)
    3.  An H2 receptor blocker (e.g., [[famotidine]] or [[ranitidine]])
*   **Novel Formulation:** An albumin-bound paclitaxel formulation (nab-paclitaxel) is now available. This modern preparation avoids the allergenic vehicle completely, eliminates the need for premedication, and is associated with a lower incidence of neurotoxicity and myelosuppression.

## Adverse Effects
Because taxanes target rapidly dividing cells, they carry a predictable toxicity profile alongside some agent-specific side effects:
*   **Myelosuppression:** Often the dose-limiting toxicity (predominantly [[neutropenia]] and [[leukopenia]]).
*   **Peripheral neuropathy:** Often presents as a "stocking-glove" sensory deficit, numbness, or tingling. 
*   **Hypersensitivity reactions:** Highly associated with the drug vehicle, requiring strict monitoring during administration.
*   **Cardiotoxicity:** Can precipitate [[Postural Hypotension|hypotension]] and [[cardiac arrhythmias]].
*   **Musculoskeletal:** Significant myalgia and arthralgia.
*   **General:** [[Alopecia Areata|Alopecia]] (hair loss) and gastrointestinal disturbances (nausea, vomiting, diarrhea).

### 🧠 Mnemonic for Taxane Adverse Effects
Remember that taxanes collect heavy **TAXES** on the body:
*   **T** - **T**ingling (Peripheral neuropathy)
*   **A** - **A**llergic reactions ([[Hypersensitivity]]) & **A**rrhythmias
*   **X** - **X**-tremely low blood counts (Myelosuppression)
*   **E** - **E**mesis & **E**dema (GI upset and hypotension)
*   **S** - **S**pindle poisons (Mechanism reminder!)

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
