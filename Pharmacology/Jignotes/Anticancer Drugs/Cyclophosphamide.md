---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1233
---

# Cyclophosphamide

### Overview of Cyclophosphamide

Cyclophosphamide is a potent and widely used antineoplastic agent belonging to the nitrogen mustard subclass of [[alkylating agents]]. It acts as a cell cycle non-specific (CCNS) drug, meaning it can kill both resting and actively dividing cells. Due to its profound effects on both [[T cells]] and [[B cells]], it also serves as a powerful immunosuppressant.

### Mechanism of Action and Metabolism

Cyclophosphamide is fundamentally a prodrug and remains completely inactive until it is metabolized in the liver. 

1. **Hepatic Activation:** It undergoes hydroxylation by hepatic [[cytochrome P450]] mixed-function oxidases, most notably the CYP2B6 isoenzyme.
2. **Metabolite Formation:** The activation process breaks the drug down into two critical metabolites:
   * **Phosphoramide mustard:** The active cytotoxic alkylating species. 
   * **Acrolein:** A highly reactive and toxic byproduct with no antineoplastic activity.
3. **Cytotoxic Effect:** Phosphoramide mustard transfers alkyl groups to [[DNA]], leading to covalent intrastrand and interstrand cross-linking. This structural damage arrests tumor growth, inhibits [[DNA Replication|DNA synthesis]], and triggers [[apoptosis]] in malignant cells.

> [!warning] Diagram Alert
> flowchart showing the hepatic metabolism of cyclophosphamide into its active metabolite phosphoramide mustard and toxic byproduct acrolein

### Pharmacokinetics

* **Route of Administration:** It is highly versatile and can be administered via the oral, intramuscular, or intravenous routes.
* **Gastrointestinal Sparing:** Because it requires activation by the liver, oral administration does not cause direct, severe cytotoxic damage to the gastrointestinal epithelium upon initial contact.
* **Elimination:** The metabolites are predominantly excreted by the kidneys into the urine.

### Therapeutic Indications

Because of its broad clinical spectrum, cyclophosphamide is a staple in both oncology and rheumatology. It is frequently utilized in combination therapy protocols, such as the R-CHOP regimen (Rituximab, Cyclophosphamide, Hydroxydaunorubicin, Oncovin, Prednisone) for lymphomas.

| **Category** | **Specific Indications** |
| :--- | :--- |
| **Hematologic Malignancies** | [[Acute lymphoblastic leukemia]] (ALL), [[chronic lymphocytic leukemia]] (CLL), [[Hodgkin lymphoma]], [[non-Hodgkin lymphoma]], [[multiple myeloma]], and [[Burkitt lymphoma]]. |
| **Solid Tumors** | [[Breast cancer]], [[ovarian cancer]], [[neuroblastoma]], [[Wilm's tumours\|Wilms tumor]], and soft-tissue sarcoma. |
| **Autoimmune & Inflammatory Diseases** | Severe[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]],[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]], [[Wegener granulomatosis]], [[systemic lupus erythematosus]], [[polyarteritis nodosa]], and [[pemphigus]]. |
| **Transplantation** | Used as conditioning or rescue therapy in [[Bone Marrow Examination and Biopsy\|bone marrow transplantation]] and other solid organ transplants. |

### Adverse Effects and Toxicity

As with most traditional chemotherapeutics, cyclophosphamide attacks all rapidly proliferating cells, leading to a steep dose-response curve for toxicities. 

* **Hemorrhagic Cystitis:** A hallmark, dose-limiting toxicity. It is caused by the accumulation of the toxic metabolite acrolein in the bladder mucosa. 
* **Myelosuppression:** Profound bone marrow depression (especially [[leukopenia]] and [[neutropenia]]) is a primary dose-limiting factor. 
* **Gastrointestinal & Dermatological:** Prominent nausea, vomiting, and severe [[Alopecia Areata|alopecia]].
* **Reproductive Toxicity:** Can cause sterility and premature [[menopause]].
* **Oncogenesis:** Mutagenic and carcinogenic properties present a significant risk (up to 5%) for the development of secondary malignancies, particularly acute leukemia and bladder cancer. 

### Management of Cyclophosphamide Toxicity

The prevention of hemorrhagic cystitis is a mandatory part of high-dose cyclophosphamide protocols. 

* **Mesna (sodium-2-mercaptoethane sulfonate):** This is a sulfhydryl donor administered intravenously alongside the chemotherapy. Mesna is concentrated in the urine where it binds covalently to acrolein, forming a non-toxic compound that is safely voided.
* **Vigorous Hydration:** Increasing fluid intake aids in flushing acrolein from the bladder rapidly.

### Memory Aid / Mnemonic

To remember the key facts about **CYCLO**phosphamide:
* **C** - **Cytochrome P450** activation (It is a prodrug requiring liver metabolism)
* **Y** - **Yuck!** (Causes significant nausea and vomiting)
* **C** - **[[Cystitis]]** (Hemorrhagic, caused by acrolein, prevented by Mesna)
* **L** - **[[Leukemia]]** & **[[Lymphoma]]** (Treats them, but can also cause secondary leukemia)
* **O** - **Oral** utility (Spares the gut mucosa due to its prodrug nature)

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
