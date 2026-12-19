---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1064
---

# Flucytosine

### Flucytosine (5-FC)

Flucytosine (5-FC) is a synthetic pyrimidine antimetabolite that acts primarily as a fungistatic agent. It is typically utilized as an adjunct therapy in the management of deep, systemic mycoses because fungal resistance develops rapidly when it is administered as monotherapy.

#### Mechanism of Action
*   **Cellular Entry:** Flucytosine enters the fungal cell via a specific cytosine permease.
*   **Enzymatic Conversion:** Once inside, the drug is deaminated by the fungal enzyme cytosine deaminase into the active metabolite [[5-fluorouracil]] (5-FU).
*   **Disruption of Function:** 5-FU is further converted into 5-fluorodeoxyuridine 5′-monophosphate and 5-fluorouridine triphosphate. These fraudulent nucleotides are incorporated into fungal RNA and inhibit thymidylate synthase, thereby disrupting both nucleic acid synthesis and protein synthesis.
*   **Synergism:** [[Amphotericin B]] enhances the activity of flucytosine by damaging the fungal cell membrane (creating pores), which increases cell permeability and allows more flucytosine to penetrate the target cell.

> [!warning] Diagram Alert
> Flowchart depicting the cellular entry of flucytosine via cytosine permease and its enzymatic conversion to 5-fluorouracil, leading to the disruption of fungal nucleic acid and protein synthesis

#### Antifungal Spectrum and Clinical Indications
Flucytosine has a narrow spectrum of activity and is largely restricted to treating severe infections in combination regimens:
*   **[[Cryptococcal Meningitis]]:** It is the gold standard when used in combination with Amphotericin B for induction therapy against meningitis caused by *[[Cryptococcus neoformans]]*. It can also be combined with [[fluconazole]] as an all-oral induction therapy (especially useful in resource-limited settings).
*   **Systemic Candidiasis:** Used alongside Amphotericin B for deeply invasive infections caused by *[[Candida albicans]]*.
*   **Urinary Tract Infections:** Can be used as a monotherapy for Candida UTIs when fluconazole is inappropriate, though resistance remains a risk with repeated use.
*   **[[Chromoblastomycosis]]:** Effective when combined with [[itraconazole]].

#### Pharmacokinetics (PK)
*   **Administration:** Can be given orally or intravenously. Oral formulations are often necessary because patients with severe fungal infections are frequently too ill to tolerate certain systemic medications, though IV is preferred in critically ill patients.
*   **Distribution:** It is widely distributed throughout body fluids, most notably achieving high and therapeutic concentrations in the [[cerebrospinal fluid]] (Organization Of Nervous System), making it excellent for treating meningitis.
*   **Elimination:** The drug has a plasma half-life of 3 to 5 hours. Approximately 90% of the dose is excreted unchanged via the kidneys. 
*   **Renal Adjustment:** Dosage *must* be strictly adjusted for patients with renal impairment to avoid severe toxicity.

**Table: Induction Dosage Adjustments for Flucytosine in Renal Impairment**
| Estimated Glomerular Filtration Rate (eGFR) | Recommended Dosage Schedule |
| :--- | :--- |
| **>50 ml/min** | 25 mg/kg every 6 hours |
| **10–50 ml/min** | 25 mg/kg every 12 hours |
| **<10 ml/min** | 25 mg/kg once daily |
| **Hemodialysis** | 25 mg/kg once daily; dose must be administered *after* dialysis |
*(Note: Adult dosages; multiply by 0.85 for female patients)*

#### Adverse Effects
Because flucytosine can be metabolized into the chemotherapeutic agent 5-FU by host intestinal flora to a small degree, it carries severe systemic toxicities if levels accumulate:
*   **Bone Marrow Suppression:** The most dangerous adverse effect, presenting as [[Definition and Classification of Anemia|anaemia]], [[neutropenia]], and thrombocytopenia.
*   **Gastrointestinal Upset:** Nausea, vomiting, and diarrhea.
*   **Hepatotoxicity:** Elevation of liver enzymes.

#### 🧠 Mnemonic for Flucytosine
Remember the acronym **FLUCY**:
*   **F** - **F**luorinated pyrimidine / **F**ungistatic / **F**ive-FU (5-FU active metabolite)
*   **L** - **L**iquid penetration (Excellent CSF levels for meningitis)
*   **U** - **U**rinary tract *Candida* infections
*   **C** - **C**ryptococcal meningitis (used with Ampho B) / **C**hromoblastomycosis (with Itraconazole)
*   **Y** - **Y**ikes! Bone marrow suppression (monitor blood counts)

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
