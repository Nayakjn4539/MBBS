---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1247
---
# Temozolomide

Temozolomide is a highly effective antineoplastic agent belonging to the class of [[alkylating agents]]. It is structurally and pharmacologically related to [[dacarbazine]] but possesses unique pharmacokinetic advantages that make it particularly suited for central nervous system malignancies.

#### Mechanism of Action
*   **Biotransformation:** Like dacarbazine, temozolomide is a prodrug that undergoes biotransformation into an active metabolite known as MTIC (methyl-triazeno-imidazole-carboxamide). 
*   **Non-Enzymatic Activation:** Unlike dacarbazine, which requires the [[cytochrome P450]] (CYP450) enzyme system in the liver for metabolic activation, temozolomide undergoes spontaneous chemical transformation to MTIC at a normal physiological pH.
*   **DNA Methylation:** The active metabolite MTIC is responsible for the methylation of [[DNA]] primarily at the O-6 and N-7 positions of guanine. This alkylation leads to DNA damage and subsequent [[apoptosis]] of the cancer cells.
*   **Enzyme Inhibition:** In addition to its direct alkylating effects, temozolomide also inhibits O-6-guanine-DNA alkyltransferase, an important DNA repair enzyme, further enhancing its cytotoxic efficacy.

> [!warning] Diagram Alert
> Flowchart showing the spontaneous non-enzymatic conversion of Temozolomide to MTIC at physiologic pH, leading to DNA methylation at guanine residues

#### Pharmacokinetics (ADME)
*   **Absorption & Administration:** Can be administered via the intravenous route (IV) or the oral route (PO). It exhibits excellent oral bioavailability, making oral dosing highly reliable.
*   **Distribution:** A major clinical advantage of temozolomide is its ability to easily cross the Blood-Brain Barrier (BBB). 
*   **Metabolism:** Spontaneous non-enzymatic conversion (independent of hepatic CYP450).
*   **Excretion:** Both the parent drug and its metabolites are primarily eliminated via urine.

#### Clinical Indications
Because it effectively penetrates the [[central nervous system]], temozolomide is considered the drug of choice for various cerebral malignancies:
1.  **Brain tumors:** Highly effective in the treatment of glioblastomas and astrocytomas.
2.  **Metastatic melanoma:** Used as a systemic therapy option for advanced or metastatic cases of [[melanoma]].

#### Adverse Effects
The toxicity profile of temozolomide mirrors that of dacarbazine:
*   **Hematologic:** Myelosuppression (bone marrow depression), which necessitates regular hematological monitoring.
*   **Gastrointestinal:** Nausea and vomiting.
*   **Neurological/Systemic:** Neuropathy and flu-like symptoms.

#### Dosage and Preparations
*   **Dose:** Typically administered as 75-150 mg/mÂ²/day (Oral/IV) or generally dosed at 100-250 mg/day.
*   **Common Brand Names:** GLIOZ, GLIOGREY. 
*   **Available Forms:** 20 mg, 100 mg, and 250 mg capsules; 100 mg/vial for injection.

---

### High-Yield Comparisons & Mnemonics

| Feature | Temozolomide | Dacarbazine |
| :--- | :--- | :--- |
| **Activation** | Spontaneous (Physiological pH) | Hepatic cytochrome P450 system |
| **Crosses BBB?** | Yes (Excellent CNS penetration) | No |
| **Primary Indication** | Glioblastomas, astrocytomas | [[Hodgkin lymphoma]], melanoma |
| **Active Metabolite** | MTIC | MTIC |

**Mnemonic to remember Temozolomide characteristics:**
**TEMO**
**T** - **T**umors of the brain (glioblastomas / astrocytomas).
**E** - **E**xcellent oral bioavailability.
**M** - **M**ethylates DNA (via MTIC) & **M**elanoma treatment.
**O** - **O**-6-guanine-DNA alkyltransferase inhibitor & N**O** CYP450 needed. 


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
