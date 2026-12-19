---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1060
---

# Anidulafungin

### Overview of Anidulafungin

Anidulafungin is a water-insoluble, semisynthetic antifungal agent belonging to the class of [[Echinocandins]]. It is extracted from the fungus *Aspergillus nidulans* (from which its name is derived). Like other echinocandins, it is considered a first-line option for deeply invasive fungal infections, particularly those caused by *Candida species*.

### Mechanism of Action
*   **Target:** Anidulafungin selectively inhibits 1,3-beta-D-glucan synthesis.
*   **Effect:** 1,3-beta-D-glucan is an essential structural component of the fungal cell wall. Inhibition of its synthesis disrupts cross-linking with chitin, severely weakening the fungal cell wall.
*   **Result:** The structurally compromised fungus succumbs to osmotic instability, leading to cell lysis and death.

> [!warning] Diagram Alert
> Flowchart showing Anidulafungin binding to the Fks subunit of glucan synthase, halting 1,3-beta-D-glucan production, and causing fungal cell wall rupture due to osmotic stress

### Antifungal Spectrum
Anidulafungin exhibits a specific and narrow spectrum of activity depending on the fungal species:
*   **Fungicidal Activity:** Highly effective and cidal against *Candida species*. 
*   **Fungistatic Activity:** Halts growth and causes morphological changes to the filaments in *Aspergillus species*.
*   **Lack of Activity:** It is inherently ineffective against *[[Cryptococcus neoformans]]*, *Trichosporon* species, *Fusarium* species, and the agents of [[mucormycosis]]. It also lacks clinically useful activity against dimorphic fungi like *[[Histoplasma capsulatum]]*.

### Pharmacokinetics (ADME)
The pharmacokinetic profile of Anidulafungin makes it distinctly unique among Echinocandins and highly useful in medically complex patients.
*   **Absorption & Administration:** Due to being water-insoluble, it must be administered exclusively via intravenous infusion.
*   **Metabolism & Excretion:** 
    *   It is cleared from the body exclusively by **slow chemical degradation** in the blood. 
    *   There is **NO hepatic metabolism** (it is not a substrate for [[cytochrome P450]] enzymes).
    *   There is **NO [[Excretion of Drugs#Renal Excretion|renal excretion]]** of the active drug.
*   **Half-life (t½):** It possesses a very long biological half-life of approximately 36 hours.

### Clinical Uses & Dosing
Anidulafungin is FDA-approved for the treatment of various forms of Candida infections, particularly in adults. Notably, unlike [[micafungin]] and [[caspofungin]], **Anidulafungin is NOT approved for use in children or premature infants**.

| Indication | Loading Dose (Day 1) | Maintenance Dose (Daily) |
| :--- | :--- | :--- |
| **[[Invasive Candidiasis]] / Candidemia** | 200 mg IV | 100 mg IV |
| **Esophageal Candidiasis** | 100 mg IV | 50 mg IV |
| **Intra-abdominal Abscess / [[Peritonitis]]** | 200 mg IV | 100 mg IV |

### Drug Interactions & Safety Profile
*   **Drug-Drug Interactions:** Because it bypasses cytochrome P450 metabolism entirely, Anidulafungin has **no clinically relevant drug-drug interactions**. This makes it an exceptionally safe choice for patients on complex, multi-drug regimens.
*   **Organ Failure Adjustments:** Because it undergoes slow chemical degradation rather than organ-based elimination, **NO dose adjustments are required** for patients with [[Acute renal failure|renal failure]] or hepatic failure.

### Resistance
While rare, resistance to Anidulafungin and other Echinocandins is an emerging clinical problem. 
*   **Mechanism:** Fungal resistance develops via genetic mutations causing amino acid substitutions in the Fks subunits of glucan synthase (specifically in the "hot spot" regions of the *FKS1* or *FKS2* genes).
*   **Note:** Multidrug transporters (efflux pumps) do not play a role in echinocandin resistance.

### 🧠 Mnemonic to Remember Anidulafungin
Think of the phrase **"A NIDULA"** to recall its unique features:
*   **A** - *[[Aspergillus]]* (Fungistatic) & Adults only (Not approved for kids!)
*   **N** - **N**o Drug-Drug interactions 
*   **I** - **I**ntravenous only 
*   **D** - **D**egradation (Cleared by slow chemical degradation, not organs)
*   **U** - **U**rine/Kidneys don't matter (No dose adjustment in renal failure)
*   **L** - **L**iver doesn't matter (No dose adjustment in hepatic failure)
*   **A** - Active against *Candida species* (Fungicidal)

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
