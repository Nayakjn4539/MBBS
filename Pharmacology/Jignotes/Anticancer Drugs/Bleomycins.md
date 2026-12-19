---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1290
---

# Bleomycins

## Overview and Classification
Bleomycin is a potent chemotherapeutic agent classified under the category of antitumor antibiotics. Unlike many conventional anticancer drugs, it exhibits unique mechanisms and a distinct toxicity profile, making it highly valuable in combination [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] regimens.

## Mechanism of Action
*   **DNA Damage:** Bleomycin exerts its cytotoxic effect by inducing DNA double-strand breaks and single-strand breaks. 
*   **Free Radical Generation:** The drug chelates intracellular [[iron]] and interacts with oxygen to generate highly reactive free radicals (such as superoxide and hydroxyl radicals). These free radicals directly attack and cleave the phosphodiester bonds of the [[DNA]] backbone.
*   **Cell Cycle Specificity:** It is a cell cycle-specific drug that causes cells to arrest primarily in the G2 phase of the [[cell cycle]].

> [!warning] Diagram Alert
> Flowchart demonstrating bleomycin entering the cell, chelating iron, reacting with oxygen to form free radicals, and subsequently causing DNA strand breakage and G2 phase arrest

## Clinical Uses and Important Regimens
Bleomycin is a cornerstone drug in several curative combination regimens for specific malignancies. Its lack of significant bone marrow suppression makes it an ideal candidate to combine with highly myelosuppressive agents.

*   **[[Hodgkin Lymphoma]]:** It is a primary component of the highly effective **ABVD regimen**.
*   **Testicular Carcinoma:** It is utilized alongside [[vinblastine]] and [[cisplatin]] or as part of the **BEP regimen** for metastatic testicular cancer.
*   **Other Malignancies:** It is also indicated in the treatment of systemic [[non-Hodgkin lymphoma]], [[Kaposi sarcoma]], and various squamous cell carcinomas.

### Standard Combination Chemotherapy Regimens
| Regimen Name | Indications | Components |
| :--- | :--- | :--- |
| **ABVD regimen** | Hodgkin lymphoma | Adriamycin (Doxorubicin), **Bleomycin**, Vinblastine, [[Dacarbazine]] |
| **BEP regimen** | Testicular carcinoma | **Bleomycin**, [[Etoposide]], Cisplatin (Platinum) |

## Adverse Effects and Toxicity
The adverse effect profile of bleomycin is uniquely characterized by severe dermatological and pulmonary toxicities, while notably sparing the bone marrow.

*   **Pulmonary Toxicity:** This is the most severe and dose-limiting adverse effect. It commonly presents as pneumonitis (patients complain of dry cough and dyspnea) and can progress to fatal pulmonary fibrosis. Baseline and periodic pulmonary function tests (especially DLCO) are mandatory.
*   **Dermatological Toxicity:** 
    *   **Flagellate dermatitis:** A classic and highly specific presentation characterized by whip-like, linear, hyperpigmented streaks, typically appearing on the back.
    *   Other skin changes include hypertrophic skin changes, generalized hyperpigmentation, [[Alopecia Areata|alopecia]], and mucositis.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity Reactions]]:** Patients frequently experience severe idiosyncratic reactions, including acute fever, chills, and occasionally [[anaphylaxis]] or [[Postural Hypotension|hypotension]].
*   **Myelosuppression:** Unlike most cytotoxic drugs, bleomycin causes *minimal to no* myelosuppression, which is its major pharmacological advantage in multi-drug protocols.

## High-Yield Mnemonics

*   **"BLEO Blows the lungs and whips the Back"** 
    *   **Blows the lungs:** Pulmonary fibrosis.
    *   **Whips the Back:** Flagellate dermatitis (whip-like marks on the back).

*   **Drugs causing Pulmonary Fibrosis: "BBM"**
    *   **B**leomycin
    *   **B**usulfan
    *   **M**ethotrexate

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
