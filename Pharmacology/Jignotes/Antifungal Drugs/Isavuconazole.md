---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1077
---

# Isavuconazole

Isavuconazole is a broad-spectrum triazole antifungal agent utilized primarily for the treatment of severe, deeply invasive fungal infections. It is formulated and administered as a water-soluble prodrug known as isavuconazonium sulfate, which is rapidly hydrolyzed by blood esterases into the active antifungal moiety, isavuconazole. 

#### Spectrum of Activity and Clinical Indications
The antimicrobial spectrum of isavuconazole is similar to that of [[voriconazole]]. It is officially approved and indicated for the treatment of:
*   **Molds:** [[Aspergillosis|Invasive aspergillosis]] (caused by Aspergillus spp.) and invasive mucormycosis (caused by the Mucorales species complex).
*   **Yeasts:** It exhibits broad activity against most yeast species, including Candida spp., [[Cryptococcus neoformans]], and [[Cryptococcus gattii]].

#### Pharmacokinetics (ADME)
Isavuconazole has a unique pharmacokinetic profile, characterized by high bioavailability and an exceptionally long half-life. 

*   **Absorption:** Supplied in both oral dosage forms and intravenous formulations. The IV formulation is notably cyclodextrin-free, which is a significant advantage over some other intravenous azole antifungals. It boasts a very high oral bioavailability of 98%. Taking the oral formulation with food reduces the area under the curve (AUC) by approximately 20%.
*   **Distribution:** Distributes extensively into human tissues. It is highly bound to [[plasma proteins]] (>99% protein bound in serum). [[Cerebrospinal fluid]] (CSF) penetration is currently unknown, and routine therapeutic drug monitoring (TDM) is not yet established as therapeutic levels have not been strictly determined.
*   **Metabolism:** Following rapid hydrolysis of the prodrug in the blood, the active drug undergoes extensive hepatic metabolism primarily via the cytochrome P450 enzyme system, specifically CYP3A4 and CYP3A5. It is also metabolized by uridine diphosphate-glucuronosyltransferases (UGT). 
*   **Excretion:** It has a markedly prolonged plasma half-life of approximately 130 hours. Less than 1% of the active drug is excreted unchanged in the urine, meaning no renal dose adjustments are required for patients with renal impairment.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Active Form** | Isavuconazole (Administered as isavuconazonium sulfate) |
| **Bioavailability** | 98% (Oral AUC reduced ~20% by food) |
| **Protein Binding** | >99% |
| **Half-Life (t1/2)** | ~130 hours |
| **Primary Metabolism** | Hepatic (CYP3A4, CYP3A5, UGT) |
| **Renal Excretion** | <1% unchanged |

> [!warning] Diagram Alert
> Flowchart illustrating the rapid hydrolysis of the prodrug isavuconazonium sulfate by blood esterases into the active isavuconazole, followed by its hepatic metabolism via CYP3A4/5 and UGT pathways.

#### Adverse Effects
Isavuconazole is generally well-tolerated, but standard antifungal side effects apply:
*   **Gastrointestinal:** Nausea, vomiting, and diarrhea.
*   **Electrolytes:** [[Hypokalemia]] (low serum potassium levels) is a frequently noted adverse effect.

#### Drug Interactions
Because it relies heavily on the hepatic enzyme system, drug interactions are a critical consideration during therapy:
*   Isavuconazole is an inhibitor of the CYP3A4 isoenzyme. Coadministration increases the plasma concentrations of other medications that are CYP3A4 substrates.
*   Its concurrent use with potent CYP3A4 inhibitors or potent CYP3A4 inducers is absolutely contraindicated. 

#### Mnemonic for Isavuconazole
To remember the core features of this drug, use the mnemonic **I-S-A-V-U**:
*   **I**ntravenous formulation is cyclodextrin-free (and highly bioavailable Orally).
*   **S**ulfate prodrug (isavuconazonium sulfate) rapidly hydrolyzed in blood.
*   **A**spergillosis and Mucormycosis are the primary target indications.
*   **V**ery long half-life (~130 hours).
*   **U**nchanged renal excretion is <1% (meaning no urinary dose adjustments or renal dose adjustments are needed).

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
