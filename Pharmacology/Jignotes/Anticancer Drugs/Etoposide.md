---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1279
---

# Etoposide

**Etoposide** is a semi-synthetic derivative of a plant alkaloid belonging to the epipodophyllotoxins class of anticancer drugs. It acts as a potent chemotherapeutic agent utilized in the management of highly proliferative solid and hematologic malignancies.

#### **Mechanism of Action**
*   **Target Enzyme:** In a normal cell, the enzyme topoisomerase II creates transient, reversible double-strand breaks in the DNA double helix to relieve positive supercoiling and torsional strain during [[DNA replication]], followed by immediate re-ligation.
*   **Inhibition:** Etoposide binds to the topoisomerase II-DNA complex and forms a persistent, non-cleavable complex. 
*   **Cytotoxic Result:** This blockade prevents the normal resealing of the DNA strands, leading to an accumulation of irreversible double-strand breaks in the [[DNA]].
*   **Cell Cycle Specificity:** The catastrophic DNA damage triggers [[apoptosis]] (programmed cell death). The drug is cell-cycle specific, primarily exerting its cytotoxic effects during the **S phase** and **G2 phase** of the [[cell cycle]].

> [!warning] Diagram Alert
> mechanism of action of etoposide binding to the topoisomerase II-DNA complex causing irreversible double-strand breaks

#### **Pharmacokinetics**
*   **Routes of Administration:** Etoposide is formulated for both the intravenous route (IV) and the oral route (PO).
*   **Metabolism:** The drug is heavily metabolized in the liver and is a well-known substrate for the CYP3A4 enzyme. Concurrent use of CYP3A4 inducers or CYP3A4 inhibitors can significantly alter drug exposure and toxicity.

#### **Therapeutic Uses**
Etoposide is highly effective against specific high-growth-fraction tumors and is conventionally utilized in standardized combination regimens:
*   **Testicular cancer:** It is a core component of the highly curative **BEP regimen** (which consists of Bleomycin, Etoposide, and [[Cisplatin]]).
*   **Small cell lung cancer (SCLC):** Considered a cornerstone therapy for SCLC, almost exclusively used in combination with Cisplatin (frequently combined with modern [[immunotherapy]] agents like atezolizumab or durvalumab).

#### **Adverse Effects & Toxicities**
*   **Myelosuppression:** This is the primary dose-limiting toxicity of etoposide, resulting in severe [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Secondary malignancies:** Long-term treatment carries a distinct and severe risk of inducing secondary [[leukemia]] (typically acute myeloid leukemia).
*   **Hypotension:** A sharp drop in blood pressure commonly occurs if the IV formulation is infused too rapidly.
*   **[[Alopecia Areata|Alopecia]]:** Reversible, but significant hair loss is common.
*   **Gastrointestinal:** Causes mild to moderate nausea and vomiting.

#### **Summary Table: Etoposide Clinical Profile**

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Topoisomerase II inhibitor / Epipodophyllotoxins |
| **Primary Target** | Topoisomerase II |
| **Mechanism** | Stabilizes the cleavable complex $\rightarrow$ irreversible double-strand breaks |
| **Clinical Uses** | Testicular carcinoma (BEP regimen), Small cell lung cancer |
| **Admin Route** | IV, PO |
| **Key Toxicities** | Myelosuppression, hypotension (if rapid IV), alopecia, secondary leukemia |
| **Metabolism** | Substrate of CYP3A4 |

#### **Mnemonic to Remember Etoposide**
**"E-T-O-P"**
*   **E** = **E**nzyme inhibited is Topoisomerase II
*   **T** = **T**esticular cancer & **T**horacic (Lung) cancer
*   **O** = **O**ral and IV administration
*   **P** = **P**ancytopenia (due to myelosuppression) & **P**ost-treatment leukemia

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
