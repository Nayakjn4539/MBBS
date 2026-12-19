---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1277
---

# Estramustine

**Classification**
*   **Broad Class:** [[Alkylating agents]].
*   **Subclass:** [[Nitrogen mustards]].
*   **Related Drugs in Subclass:** It is classified alongside other established nitrogen mustards such as [[bendamustine]], [[chlorambucil]], [[cyclophosphamide]], ifosfamide, and [[melphalan]].

**Mechanism of Action**
*   **Primary Target:** The core cellular target is [[DNA]]. 
*   **Molecular Action:** Estramustine functions primarily by inducing **intrastrand cross-linking** of DNA. This structural distortion of the DNA double helix heavily disrupts normal cellular processes, triggering neoplastic cell death.
*   **Tumor Kinetics:** Because it is a cytotoxic drug, the destruction of [[Molecualr Basis of Cancer|cancer cells]] by estramustine follows **first-order kinetics**. This principle is referred to as the **log kill phenomenon**, meaning that a specific therapeutic dose of the drug destroys a constant *fraction* of the malignant cells, rather than a constant *absolute number*. 

> [!warning] Diagram Alert
> mechanism of DNA intrastrand cross-linking by nitrogen mustards like estramustine

**Table: Overview of Nitrogen Mustards**

| Drug Category | Examples within Class | Primary Mechanism of Action |
| :--- | :--- | :--- |
| **Nitrogen mustards** | **Estramustine**, Bendamustine, Chlorambucil, Cyclophosphamide, Ifosfamide, Melphalan | Intrastrand cross-linking of DNA |

*Note: The following specific composition and clinical indication details for estramustine are not found in the provided sources and are included for complete exam-readiness. You may want to independently verify this information.*
*   **Unique Composition:** Estramustine is an anti-neoplastic combination molecule uniquely composed of a nitrogen mustard linked to an [[Cholesterol to steroid hormones|estradiol]] derivative. 
*   **Clinical Indication:** Because of its dual action (cytotoxic properties from the mustard and anti-androgenic properties from the estrogen), it is highly specific for and primarily indicated in the treatment of advanced and metastatic prostate cancer. 

**Mnemonic to Remember Estramustine**
*   **"Estra-Must-Link"**
    *   **Estra:** Reminds you of the estradiol component used for prostate cancer (*not in sources*).
    *   **Must:** Reminds you it is a **Nitrogen mustard**.
    *   **Link:** Reminds you of its mechanism: intrastrand cross-linking of DNA.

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
