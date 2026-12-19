---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1072
---

# Triazoles

### Classification and Mechanism of Action

**Triazoles** represent a major class of systemic antifungal agents that are widely used to treat both superficial and deeply invasive mycoses. 

*   **Mechanism of Action:** Triazoles exert their antifungal effects by targeting the fungal cell membrane. They inhibit the [[cytochrome P450]]-dependent enzyme 14-alpha-demethylase, which is essential for the synthesis of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] from lanosterol. The depletion of ergosterol and the subsequent accumulation of toxic sterol precursors disrupt the permeability and function of the fungal cell membrane, leading to cell death.
*   **Selectivity:** Triazoles have a much higher affinity for fungal cytochrome P450 enzymes compared to human cytochrome P450 enzymes, though clinically significant drug interactions still occur due to their inhibitory effects on human hepatic enzymes.

> [!warning] Diagram Alert
> mechanism of action of triazoles showing inhibition of 14-alpha-demethylase and ergosterol depletion in the fungal cell membrane

---

### Individual Triazole Agents

#### 1. [[Fluconazole]]
*   **Pharmacokinetics:** Highly bioavailable orally and can also be given intravenously. It exhibits minimal hepatic metabolism and is primarily excreted largely unchanged in the urine. The drug has excellent tissue penetration, including crossing the Blood-Brain Barrier to achieve high therapeutic concentrations in the [[cerebrospinal fluid]] (CSF) and ocular fluids. Its plasma half-life is approximately 25 hours.
*   **Clinical Uses:** 
    *   *First-line:* Vaginal candidiasis (a single 150 mg oral dose is highly effective).
    *   *Other indications:* Oropharyngeal candidiasis (thrush), esophageal candidiasis, candidemia, and maintenance therapy for [[cryptococcal meningitis]] in [[HIV  AIDS|HIV]] patients.
    *   *Limitations:* Ineffective against [[Aspergillus]] species and [[mucormycosis]].
*   **Adverse Effects:** Generally well-tolerated. Common side effects include nausea, headache, and skin rash. Rare complications include [[Alcohol Toxicity\|hepatotoxicity]] and [[Stevens-Johnson syndrome]]. It is highly teratogenic (associated with [[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]]) and must be avoided during pregnancy.
*   **Drug Interactions:** Inhibits CYP3A4 and CYP2C9, elevating the plasma levels of interacting drugs like [[phenytoin]], [[Warfarin Sodium|warfarin]], and [[sulfonylureas]].

#### 2. [[Itraconazole]]
*   **Pharmacokinetics:** Available as capsules and an oral solution. It accumulates in tissues, making it useful for superficial infections.
*   **Clinical Uses:**
    *   Preferred for treating dimorphic fungi, including [[histoplasmosis]], [[blastomycosis]], and [[sporotrichosis]].
    *   Used as *pulse therapy* (e.g., 200 mg twice daily for one week, followed by three weeks off) for [[onychomycosis]] (tinea unguium).
    *   Effective for severe [[tinea versicolor]] and maintenance therapy for disseminated histoplasmosis in HIV patients.
*   **Adverse Effects:** High risk of severe hepatotoxicity, gastrointestinal disturbances, and severe drug interactions. 

#### 3. [[Voriconazole]]
*   **Pharmacokinetics:** Exhibits non-linear metabolism, meaning small dose changes can cause unpredictable and disproportionate increases in systemic drug exposure. High oral bioavailability (96%), which is reduced by high-fat meals. 
    *   **Genetic Polymorphism:** Metabolized primarily by CYP2C19 and CYP2C9. Up to 20% of Asian patients are homozygous poor metabolizers for CYP2C19, leading to up to a 4-fold increase in drug exposure compared to patients of other ethnicities. 
    *   **IV Formulation Warning:** The intravenous formulation is solubilized using sulfobutyl ether beta-cyclodextrin (SBECD). This excipient accumulates in patients with [[Acute renal failure|renal failure]] (creatinine clearance < 50 mL/min), so the oral formulation is preferred in these patients.
*   **Clinical Uses:**
    *   The drug of choice for [[Aspergillosis|invasive aspergillosis]] (superior to [[Amphotericin B]]).
    *   Salvage therapy for Fusarium and Pseudallescheria boydii infections.
*   **Adverse Effects:** 
    *   **Visual hallucinations** and auditory hallucinations (especially after the first IV dose at night).
    *   QTc prolongation.
    *   Teratogenicity (contraindicated in pregnancy).

#### 4. [[Isavuconazole]]
*   **Pharmacokinetics:** Broad-spectrum agent supplied as a prodrug, Isavuconazonium, in both IV and oral formulations. It is rapidly hydrolyzed by blood esterases to the active drug Isavuconazole. It is metabolized by CYP3A4 and uridine diphosphate-glucuronosyltransferase (UGT).
*   **Clinical Uses:** Approved for the treatment of invasive aspergillosis and invasive mucormycosis.
*   **Adverse Effects:** Nausea, vomiting, diarrhea, and [[hypokalemia]]. 
*   **Drug Interactions:** Inhibits CYP3A4 and is contraindicated with potent CYP3A4 inhibitors or inducers.

#### 5. [[Posaconazole]]
*   **Clinical Uses:** Broad-spectrum azole noted particularly for its activity against Mucorales species. It is indicated for the treatment of mucormycosis and prophylaxis of invasive Aspergillus and [[Candida Albicans|Candida]] infections in severely immunocompromised patients.

---

### Mnemonic for Triazoles

*   **F**luconazole goes to the **F**luid (excellent CSF penetration).
*   **V**oriconazole causes **V**isual changes/hallucinations.

---

### Summary Comparison of Key Triazoles

| Drug | Primary Clinical Indications | Notable Pharmacokinetic Features | Unique Adverse Effects |
| :--- | :--- | :--- | :--- |
| **Fluconazole** | Cryptococcal meningitis, vaginal candidiasis, esophageal candidiasis | Excellent CSF penetration; renally excreted largely unchanged | Teratogenicity (Tetralogy of Fallot) |
| **Itraconazole** | Histoplasmosis, blastomycosis, onychomycosis | Tissue accumulation; pulse therapy utilized | Severe hepatotoxicity |
| **Voriconazole** | Invasive aspergillosis (Drug of choice) | Nonlinear PK; metabolized by CYP2C19; IV form contains cyclodextrin | Visual hallucinations, QTc prolongation |
| **Isavuconazole** | Invasive aspergillosis, invasive mucormycosis | Administered as prodrug Isavuconazonium | Hypokalemia |
| **Posaconazole** | Mucormycosis, fungal prophylaxis | Broad spectrum | GI disturbances |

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
