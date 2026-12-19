---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1291
---
# Mitomycin C

**Mitomycin C** is a highly toxic antineoplastic drug classified under **antitumor antibiotics**. Although it has natural origins, it functions primarily through DNA alkylation and oxidative stress to induce [[apoptosis]] in cancer cells. 

#### Classification
*   **Broad Class:** Anticancer drugs / Cytotoxic drugs
*   **Subclass:** Antitumor antibiotics (often grouped functionally with [[alkylating agents]])

---

#### Mechanism of Action
Mitomycin C requires intracellular activation to exert its cytotoxic effects:
1.  **DNA Cross-linking:** It is transformed intracellularly into an active form that acts as a potent **alkylating agent**. This active metabolite cross-links strands of [[DNA]], thereby inhibiting [[DNA Replication|DNA synthesis]] and function.
2.  **Oxidative Stress:** The drug also generates **free radicals**, which induce severe, irreversible DNA damage and strand breaks.

> [!warning] Diagram Alert
> Flowchart showing the intracellular transformation of Mitomycin C into its active alkylating form, subsequent DNA cross-linking, generation of free radicals, and the resulting induction of cell death

---

#### Pharmacokinetics (ADME)
*   **Absorption / Administration:** Administered primarily via **intravenous infusion** (IV). It is also given via **intravesical instillation** (directly into the [[urinary bladder]]) or used topically in the eye.
*   **Distribution:** Distributes widely throughout body tissues. Notably, it does **not** cross the Blood-Brain Barrier and is not detected in the [[central nervous system]] (CNS).
*   **Metabolism (Inactivation):** Inactivated rapidly via **hepatic metabolism** and by chemical conjugation with sulfhydryls in various tissues. 
*   **Half-Life:** Rapidly cleared with a plasma $t_{1/2}$ of 25 to 90 minutes.
*   **Excretion:** Less than 10% of the active, unchanged drug is excreted through the urine or [[bile]].

---

#### Clinical Uses
Due to its high toxicity, the systemic use of Mitomycin C is largely restricted to highly specific oncological and surgical indications:

| Indication | Treatment Strategy & Route |
| :--- | :--- |
| **Anal cancer** | Used as a first-line component combined with **[[5-fluorouracil]]** ([[5-Fluorouracil\|5-FU]]), **[[cisplatin]]**, and **[[radiation therapy]]**. Given via IV bolus. |
| **Superficial bladder tumours** / Transitional cell carcinomas | Treated topically by direct **intravesical instillation** into the bladder, which minimizes systemic toxicity. |
| **Glaucoma surgery** | Applied locally as a topical adjunct to reduce tissue scarring and fibrosis post-surgery. |
| **Laryngo-tracheal stenosis** | Applied topically to prevent stricture and scar formation in the airway. |

---

#### Adverse Effects & Toxicity
Mitomycin C is a highly toxic agent, and its administration requires strict monitoring. The primary targets of toxicity are the **bone marrow** and the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]** (GIT).

*   **Myelosuppression (Bone Marrow Suppression):** This is the most significant and dose-limiting toxicity. It is characteristically **delayed**, meaning [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]] may peak several weeks after administration. Because of this, dosing cycles must be spaced widely apart.
*   **Hemolytic-uremic syndrome (HUS):** A rare but potentially fatal condition characterized by microangiopathic hemolytic anemia, thrombocytopenia, and [[Acute renal failure|renal failure]].
*   **Gastrointestinal toxicity:** Presents commonly as nausea, vomiting, and mucositis.
*   **Tissue Necrosis:** Extravasation during IV administration can lead to severe local [[tissue necrosis]].

---

#### Dosage & Administration
*   **Standard Systemic Dose:** Administered as a single IV bolus of **6 to 20 mg/mÂ²** of [[Normal maintenance fluid and electrolyte requirements|body surface area]] (BSA) (commonly 10 mg/mÂ²).
*   **Dosing Interval:** Because of the characteristic *delayed myelosuppression*, injections are repeated only after **6 to 8 weeks** (modified based on hematological recovery).
*   **Indian Brand Names:** MITOCIN, ALMITO (available as 2 mg and 10 mg injection vials).

---

#### ðŸ§  Mnemonic to Remember Mitomycin C
**M-I-T-O-C**
*   **M** - **Myelosuppression** (Characteristically **Delayed**)
*   **I** - **Intravesical instillation** (For superficial bladder tumours)
*   **T** - **Toxicities** prominent: Hemolytic-uremic syndrome (HUS) & Gastrointestinal tract
*   **O** - **Ophthalmic adjunct** (Prevents scarring in glaucoma surgery)
*   **C** - **Cancer of the anus** (Combined with 5-FU and Cisplatin)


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
