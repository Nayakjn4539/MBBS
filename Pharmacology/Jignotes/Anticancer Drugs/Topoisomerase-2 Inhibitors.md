---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1278
---

# Topoisomerase-2 Inhibitors

## Overview and Mechanism of Action
Topoisomerase II is a crucial nuclear enzyme that relieves torsional strain (positive supercoiling) created during [[DNA replication]] and DNA transcription. 
*   **Normal Physiology**: The enzyme creates transient double-strand DNA breaks, allows another [[DNA]] strand to pass through the break to relieve tension, and then reseals (ligates) the broken ends.
*   **Mechanism of Inhibition**: Topoisomerase-2 inhibitors bind to the topoisomerase-DNA complex, stabilizing the intermediate "cleavable complex." This prevents the re-ligation step, leading to an accumulation of irreversible double-strand DNA breaks. The resulting extensive DNA damage activates intracellular pathways that trigger [[apoptosis]] (programmed cell death).

> [!warning] Diagram Alert
> Normal catalytic cycle of topoisomerase II enzyme on double-stranded DNA vs. the stabilization of the persistent cleavable complex by etoposide leading to irreversible double-strand breaks

## Major Drug Classes and Clinical Pharmacology
There are two primary categories of anticancer drugs that exert their cytotoxic effects by targeting topoisomerase II: the **Epipodophyllotoxins** and the **Anthracyclines** (including related anthracenediones).

### 1. Epipodophyllotoxins
These are semi-synthetic derivatives of podophyllotoxin, a plant alkaloid extracted from the mandrake plant. 

*   **Key Drugs**: [[Etoposide]], Teniposide.
*   **Cell Cycle Specificity**: These agents are **cell cycle specific** and exert their maximal cytotoxic effects in the late [[Cell Cycle|S phase]] and the G2 phase of the cell cycle.
*   **Therapeutic Uses**:
    *   Testicular cancer (First-line component of the **BEP** regimen: Bleomycin, Etoposide, [[Cisplatin]]).
    *   Small cell lung cancer (often combined with Cisplatin).
    *   [[Hodgkin lymphoma]] and [[non-Hodgkin lymphoma]].
    *   [[Acute lymphoblastic leukemia]] (ALL).
*   **Adverse Effects**:
    *   **Myelosuppression**: This is the primary dose-limiting toxicity (predominantly [[leukopenia]]).
    *   **Secondary Malignancies**: Increased risk of developing secondary [[acute myeloid leukemia]] (AML) years after treatment.
    *   [[Alopecia Areata|Alopecia]], nausea, vomiting, and [[Postural Hypotension|hypotension]] (if infused too rapidly intravenously).

> **Mnemonic for Etoposide indications:**
> **E**toposide targets the **E**xtremes of the body:
> **T**op (Lungs - Small cell lung cancer)
> **O**t (Bottom - Testicular cancer) 

### 2. Anthracyclines and Related Agents
These are cytotoxic antibiotics originally isolated from *Streptomyces* bacteria, widely used for diverse hematologic and solid malignancies.

*   **Key Drugs**: [[Doxorubicin]], [[Daunorubicin]], [[Epirubicin]], [[Idarubicin]], and the related anthracenedione [[Mitoxantrone]].
*   **Multiple Mechanisms of Action**:
    1.  **Inhibition of topoisomerase II** (Primary mechanism).
    2.  **DNA intercalation**: They insert themselves between DNA base pairs, physically blocking [[DNA polymerase]] and [[Inhibitors of RNA Synthesis\|RNA polymerase]], thereby halting DNA synthesis and RNA synthesis.
    3.  **Generation of Free radicals**: They interact with molecular oxygen and iron to generate highly reactive superoxide radicals and hydroxyl radicals. This causes extensive [[lipid peroxidation]] and cleavage of DNA strands. *(Note: Mitoxantrone produces significantly fewer free radicals, which reduces its cardiotoxic potential).*
*   **Cell Cycle Specificity**: These drugs are generally considered **cell cycle nonspecific**, although they are most active during the S phase.
*   **Therapeutic Uses**:
    *   Doxorubicin: [[Breast cancer]], sarcomas, Hodgkin lymphoma (component of ABVD regimen), and non-Hodgkin lymphoma (component of CHOP regimen).
    *   Daunorubicin & Idarubicin: Primarily used for acute myeloid leukemia (AML) induction therapy.
    *   Mitoxantrone: Acute myeloid leukemia, advanced prostate cancer, and advanced [[multiple sclerosis]].
*   **Adverse Effects**:
    *   **Cardiotoxicity**: 
        *   *Acute*: [[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]], [[myocarditis]] (usually reversible).
        *   *Chronic*: Dose-dependent, irreversible [[dilated cardiomyopathy]] progressing to [[Heart failure|congestive heart failure]]. 
        *   *Rescue*: Dexrazoxane (an intracellular iron chelator) is used to prevent or reduce anthracycline-induced cardiotoxicity.
    *   **Vesicant action**: Extravasation during IV infusion causes severe local [[tissue necrosis]].
    *   **Red urine**: Anthracyclines can cause a harmless red discoloration of urine (often termed "ruby red"). Mitoxantrone may cause a blue-green discoloration of urine, sclera, or nails.
    *   Myelosuppression, alopecia, and stomatitis.

> **Mnemonic for Anthracyclines:**
> **"RUBY-cin"** (doxo**rubicin**, dauno**rubicin**, epi**rubicin**):
> **R**ed urine (harmless)
> **R**ed heart (Cardiotoxicity - give Dexrazoxane to rescue)

## Summary Comparison of Topoisomerase-2 Inhibitors

| Feature | Epipodophyllotoxins (e.g., Etoposide) | Anthracyclines (e.g., Doxorubicin) |
| :--- | :--- | :--- |
| **Cell Cycle Specificity** | G2 phase and late S phase (CCS) | Cell cycle nonspecific (CCNS) |
| **Free Radical Generation**| No | Yes (Iron-dependent) |
| **DNA Intercalation** | No | Yes |
| **Dose-Limiting Toxicity** | Myelosuppression | Myelosuppression & Cardiotoxicity |
| **Key Antidote / Rescue** | None specific | Dexrazoxane (for cardiotoxicity) |

## Resistance Mechanisms
Tumor cells frequently develop resistance to topoisomerase-2 inhibitors through the following pathways:
1.  **Overexpression of efflux pumps**: Amplification of the **MDR1 gene**, leading to increased levels of P-glycoprotein (an ATP-binding cassette transporter) that actively pumps the drugs out of the cancer cells.
2.  **Target alteration**: Mutations in the gene encoding topoisomerase II, leading to decreased enzyme expression or reduced affinity of the drug for the enzyme.
3.  **Enhanced DNA repair**: Upregulation of intracellular [[DNA repair mechanisms]] that counteract the strand breaks induced by the drugs.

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
