---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1272
---

# Vinblastine

**Class & Origin:**
*   **Drug Class:** Antineoplastic Agents / Microtubule-Damaging Agents / Mitotic Inhibitors.
*   **Subclass:** [[Vinca Alkaloids]].
*   **Origin:** Naturally occurring purified alkaloid derived from the periwinkle plant (*Catharanthus roseus* / *Vinca rosea*).

---

#### Mechanism of Action
Vinblastine targets the structural integrity of the cell during division.
*   **Tubulin Binding:** It binds specifically to the microtubular protein known as tubulin.
*   **Inhibition of Polymerization:** By binding to tubulin, it prevents its polymerization and the subsequent assembly of [[microtubules]].
*   **Disruption of Mitosis:** This action causes the disruption of the mitotic spindle and profoundly interferes with normal cytoskeletal function. 
*   **Cell Cycle Arrest:** As chromosomes fail to move apart during mitosis, the cell undergoes metaphase arrest. 
*   **Specificity:** It is highly cell cycle-specific, acting exclusively during the **[[Cell Cycle|M phase]]** (mitotic phase) of the cell cycle.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of Vinblastine mechanism of action: Vinblastine administration -> Binding to tubulin -> Prevention of microtubule polymerization -> Disruption of mitotic spindle -> Metaphase arrest in M-phase -> Cell death

---

#### Pharmacokinetics & Administration
*   **Route:** Administered primarily via intravenous injection (IV infusion). 
*   **Dosage:** 0.1-0.15 mg/kg IV weekly for 3 doses (available as trade names *UNIBLASTIN*, *CYTOBLASTIN* in 10 mg/vial injections).
*   **Metabolism:** Metabolized in the liver by microsomal enzymes.
*   **Excretion:** Largely excreted through the gut/feces.
*   **Dose Modification:** Doses must be reduced by 50% in patients with impaired liver function, specifically if plasma bilirubin is > 1.5 mg/dL.
*   **Resistance Mechanism:** Vinca alkaloids are substrates for the P-glycoprotein efflux pump, which is a primary mechanism for acquired multidrug resistance in tumor cells.

---

#### Clinical Uses (Indications)
Vinblastine is utilized as a single agent or as a crucial component of multi-drug regimens for a variety of solid tumors and hematologic malignancies:

| Malignancy | Clinical Application / Combination Regimen |
| :--- | :--- |
| **[[Hodgkin Lymphoma]]** | Core component of the curative **ABVD regimen** (Adriamycin/[[Doxorubicin]], Bleomycin, Vinblastine, [[Dacarbazine]]). |
| **[[Non-Hodgkin Lymphoma]]** | Used in combination therapy for systemic forms. |
| **Testicular Carcinoma** | Curative therapy for metastatic disease; traditionally administered alongside Bleomycin and [[Cisplatin]]. |
| **[[Breast Carcinoma]]** | Used in advanced or metastatic breast cancers. |
| **[[Kaposi Sarcoma]]** | Highly active against this vascular tumor. |
| **[[Neuroblastoma]]** | Used in pediatric oncology regimens. |
| **Other Malignancies** | Shows activity against Bladder cancer, [[Choriocarcinoma]], and [[Langerhans cell histiocytosis]]. |

---

#### Adverse Effects & Toxicity
The toxicity profile of Vinblastine differs significantly from its closely related counterpart, [[Vincristine]].

*   **Myelosuppression (Dose-Limiting Toxicity):** 
    *   Causes prominent bone marrow suppression, making it much more myelotoxic than vincristine.
    *   [[Leukopenia]] reaches its maximum (nadir) in 7 to 10 days post-administration.
*   **Local Toxicity (Extravasation):**
    *   Severe vesicant. Subcutaneous extravasation during IV infusion causes painful irritation, [[tissue necrosis]], and severe ulceration. 
    *   It should *never* be injected into an extremity with impaired circulation.
*   **Gastrointestinal Effects:** Can cause nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and anorexia.
*   **Neurological Effects:** It is considered the *least neurotoxic* Vinca alkaloid; neurotoxicity (such as peripheral neuritis) is much less marked compared to vincristine.
*   **Endocrine Abnormalities:** Has been associated with the development of Syndrome of inappropriate antidiuretic hormone secretion (SIADH).
*   **[[Alopecia Areata|Alopecia]]:** Reversible hair loss can occur, though it is less severe than with vincristine.

---

#### ðŸ§  High-Yield Mnemonics

*   **"Vin-BLAST-ine BLASTS the Bone Marrow"**
    *   To remember the major dose-limiting toxicity of Vinblastine is profound myelosuppression (unlike Vincristine, which "crisps the nerves" causing neurotoxicity).
*   **ABVD Regimen for Hodgkin's**
    *   **A**driamycin (Doxorubicin)
    *   **B**leomycin
    *   **V**inblastine
    *   **D**acarbazine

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
