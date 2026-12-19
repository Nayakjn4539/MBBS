---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1092
---

# Cidofovir

### Classification and Chemistry
*   **Class:** Antiviral agent (specifically targeting DNA viruses).
*   **Chemistry:** It is an acyclic nucleotide analog of cytosine.
*   **Key Distinguishing Feature:** Because it is a *nucleotide* (already possesses a phosphate group), its activation is **not dependent on viral enzymes** (like viral thymidine kinase). It solely relies on host cellular kinases for conversion to its active diphosphate form.

### Mechanism of Action
> [!warning] Diagram Alert
> Flowchart illustrating the intracellular activation of Cidofovir by host cellular kinases into its active diphosphate form, followed by the competitive inhibition of viral DNA polymerase and termination of the viral DNA chain

1.  Cidofovir enters the host cell.
2.  It undergoes phosphorylation strictly via host cellular phosphokinases to form the active intracellular metabolite, cidofovir diphosphate.
3.  The active metabolite competitively inhibits viral DNA polymerase, halting viral DNA synthesis and viral replication.

### Clinical Indications
*   **Primary Indication:** Treatment of Cytomegalovirus retinitis (CMV retinitis) in immunocompromised patients, particularly those with [[Acquired Immunodeficiency Syndrome]] ([[AIDS]]).
    *   *Note:* The widespread use of [[Ritonavir|highly active antiretroviral therapy]] (HAART) has significantly reduced the incidence of CMV infections, subsequently decreasing the routine use of this drug.
*   **Other Uses:** 
    *   Drug of choice (administered via intralesional injection) for recurrent respiratory papillomatosis.
    *   Used against acyclovir/ganciclovir-resistant strains of [[herpes simplex virus]] ([[HSV Infection|HSV]]) and [[cytomegalovirus]] ([[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]), since it bypasses the need for viral activating enzymes.

### Pharmacokinetics and Administration

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Intravenous infusion (IV). Oral bioavailability is extremely low (< 5%). |
| **Dosing Schedule** | Administered 3–5 mg/kg IV weekly (or every 2 weeks) infused over 1 hour. |
| **Intracellular Half-life** | The active intracellular metabolite has a very slow elimination rate, allowing for prolonged dosage intervals. This is highly advantageous as it eliminates the need for a permanent venous access line (which is required for drugs like [[Valganciclovir\|ganciclovir]]). |
| **Excretion** | Primarily eliminated unchanged via [[Excretion of Drugs#Renal Excretion\|renal excretion]]. It can be cleared by high-flux hemodialysis. |

### Adverse Effects
*   **Nephrotoxicity:** This is the most significant, dose-limiting adverse effect. It presents as proximal tubular damage.
*   **[[Neutropenia]]:** Can lead to an increased risk of secondary bacterial or fungal infections.
*   **[[Metabolic acidosis]]:** May occur alongside renal impairment.
*   **Ocular hypotony:** Reduced intraocular pressure.

### Contraindications and Precautions
*   **Absolute Contraindications:** Patients with pre-existing renal impairment or those currently taking other nephrotoxic drugs (e.g., [[aminoglycosides]], [[amphotericin B]]).

### The "Probenecid Protocol" (High-Yield Exam Point)
To mitigate the severe nephrotoxicity associated with this drug, a specific administration protocol is mandatory:
1.  **Probenecid (Oral):** Administered concurrently. It competes for the organic anion transporters in the renal proximal tubule, preventing the toxic accumulation of the antiviral drug in the renal tubular cells.
2.  **Normal Saline (IV):** Active hydration using intravenous fluids is required to ensure adequate urine flow and further protect the kidneys.

### Mnemonic
To remember the key features of Cidofovir, use **CID-O-FOVIR**:
*   **C** - Cytosine analog / CMV retinitis
*   **I** - **I**ndependent of viral kinase (it's already a nucleotide)
*   **D** - DNA polymerase inhibitor
*   **O** - **O**ral Probenecid is required to prevent toxicity
*   **F** - **F**luids (normal saline) must be given
*   **O** - **O**uch, my kidneys! (Severe Nephrotoxicity)
*   **VIR** - Viral infection treatment for acyclovir/ganciclovir resistant strains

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
