---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1058
---

# Caspofungin

Caspofungin is a systemic antifungal agent and the first approved member of the [[Echinocandins]] class. It is a semi-synthetic cyclic lipopeptide that offers a unique mechanism of action compared to older antifungal agents like polyenes or azoles, specifically targeting the fungal cell wall rather than the cell membrane.

#### Mechanism of Action
*   **Target:** Caspofungin non-competitively inhibits **1,3-beta-D-glucan synthase**, an enzyme complex present in the plasma membrane of sensitive fungi.
*   **Effect:** This enzyme is responsible for the synthesis of 1,3-beta-D-glucan, an essential fibrillar polysaccharide component of the fungal cell wall. 
*   **Result:** Inhibition of cross-linking between chitin and beta-glucan leads to a weakened cell wall, resulting in severe osmotic susceptibility, cell lysis, and ultimately, fungal cell death.

> [!warning] Diagram Alert
> mechanism of action of echinocandins on the fungal cell wall inhibiting beta-1,3-glucan synthase

#### Antimicrobial Spectrum
The activity of Caspofungin is highly specific to fungi that rely on 1,3-beta-D-glucan for structural integrity.
*   **Fungicidal Activity:** Highly active and fungicidal against most **[[Candida Albicans|Candida]]** species (including non-albicans species like *C. glabrata* and *C. krusei*).
*   **Fungistatic Activity:** Halts growth and causes morphological changes to the filaments of **[[Aspergillus]]** species.
*   **Lack of Activity:** It does **not** have clinically useful activity against [[Cryptococcus neoformans]], Trichosporon, Fusarium, agents of [[mucormycosis]] (Zygomycetes), or dimorphic fungi like *Histoplasma capsulatum*.

#### Pharmacokinetics (ADME)
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Not absorbed orally. Must be administered via slow intravenous infusion (typically over 1 hour). |
| **Distribution** | Widely distributed into tissues, but it **does not penetrate the [[cerebrospinal fluid]] (CSF)**. Highly protein-bound. |
| **Metabolism** | Extensive hepatic metabolism primarily via peptide hydrolysis and N-acetylation. It is *not* significantly metabolized by the [[cytochrome P450]] (CYP) system. |
| **Elimination** | Metabolites are slowly excreted in both urine and feces. The plasma half-life is approximately 9 to 11 hours. |
| **Dose Adjustments** | No dose adjustment is needed for renal impairment. However, a dose reduction is required in patients with moderate **hepatic insufficiency**. |

#### Clinical Indications and Dosing
Caspofungin requires a **loading dose**, distinguishing it from some other antifungals in similar settings.

1.  **[[Invasive Candidiasis]] and Candidemia:** Used as a first-line agent for initial treatment.
2.  **Esophageal Candidiasis:** Administered when patients are unresponsive or intolerant to azole therapies.
3.  **Invasive [[Aspergillosis]]:** Approved primarily as **salvage therapy** for patients who fail to respond to or are intolerant of standard agents (e.g., [[Amphotericin B]] formulations or [[Voriconazole]]).
4.  **Empirical Therapy:** Used in persistently febrile, neutropenic patients with suspected systemic fungal infections.

*   **Standard Dosing (Adults):** 70 mg loading dose infused IV over 1 hour on day 1, followed by 50 mg daily maintenance dose.
*   *Hepatic adjustment:* Reduce the maintenance dose to 35 mg daily in patients with moderate hepatic failure.

#### Adverse Effects
Caspofungin is generally well tolerated, with organ toxicity being exceedingly rare compared to agents like Amphotericin B.
*   **Infusion-related Reactions:** Acute febrile reactions, flushing, and phlebitis at the injection site (can be mediated by histamine release).
*   **Gastrointestinal:** Nausea, vomiting.
*   **Systemic/Metabolic:** Rash, dyspnea, [[hypokalemia]] (low potassium), and joint pain.

#### Drug Interactions
While not heavily dependent on the CYP450 system for its own clearance, Caspofungin has a few highly tested and clinically relevant interactions.

| Co-administered Drug | Interaction Effect | Clinical Management |
| :--- | :--- | :--- |
| **[[Cyclosporine]]** | Markedly increases the AUC of Caspofungin. Associated with a high incidence of elevated hepatic transaminases. | Concurrent use is generally not recommended or requires extremely careful monitoring of liver enzymes. |
| **[[Tacrolimus]]** | Caspofungin can increase blood levels of tacrolimus by approximately 16%. | Requires standard therapeutic drug monitoring of tacrolimus levels and possible dose adjustments. |
| **CYP3A4 Inducers** (e.g., **[[Rifampin]]**, [[Phenytoin]], [[Carbamazepine]]) | Enhances clearance and causes a slight reduction in Caspofungin plasma levels. | The maintenance dose of Caspofungin should be increased to 70 mg daily (abolishing the step-down to 50 mg) for patients on rifampin. |

#### Mechanisms of Resistance
Resistance is becoming an emerging clinical problem, especially in *Candida glabrata*.
*   Resistance occurs due to point mutations leading to amino acid substitutions in the **Fks subunits** (FKS1 and FKS2 genes) of the glucan synthase enzyme complex.
*   This alters the binding target, significantly elevating the minimum inhibitory concentration (MIC). 
*   Multidrug efflux pumps do *not* play a significant role in echinocandin resistance.

> **Mnemonic for Caspofungin properties:** **C-A-S-P-O**
> **C**ell wall synthesis inhibitor (1,3-beta-D-glucan synthase)
> **A**spergillus (used as salvage therapy)
> **S**low IV infusion only (Not oral)
> **P**hlebitis / **P**otassium low (Hypokalemia)
> **O**nly loading dose required (70 mg → 50 mg)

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
