---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 943
---

# Dicloxacillin

**Dicloxacillin** is a narrow-spectrum, semisynthetic penicillin belonging to the class of Beta-Lactam Antibiotics. It is specifically categorized as an isoxazolyl penicillin and is highly resistant to both gastric acid and degradation by bacterial penicillinase enzymes.

#### Antimicrobial Spectrum and Susceptibility
*   **Target Organisms:** Dicloxacillin is primarily indicated for infections caused by penicillinase-producing staphylococci. It exhibits greater activity against these organisms compared to [[methicillin]].
*   **Limitations:** It is **not** active against methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]). 
*   **Narrow Spectrum:** Its activity against [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]-sensitive organisms is weaker than that of natural penicillins, meaning it should not be used as a substitute for treating infections susceptible to Penicillin G.

#### Pharmacokinetics (ADME)

> [!warning] Diagram Alert
> flowchart showing the absorption of dicloxacillin on an empty stomach versus with food, its high plasma protein binding, and its dual elimination pathways via the kidney and biliary system

*   **Absorption:** It is administered via the oral route and is rapidly but incompletely absorbed, with a bioavailability ranging from 30% to 80%. Absorption is significantly improved when taken on an empty stomach (1 hour before or 2 hours after meals). Peak plasma concentrations are reached within 0.5 to 1.6 hours.
*   **Distribution:** Dicloxacillin exhibits very high plasma protein binding (ranging from 90% to 95.8%). It penetrates the [[cerebrospinal fluid]] (Organization Of Nervous System) in concentrations adequate for the therapy of staphylococcal meningitis.
*   **Metabolism & Excretion:** Elimination occurs rapidly via the kidneys as well as through hepatic degradation and biliary excretion. Renal excretion involves active [[tubular secretion]] mediated by organic anion transporters (OAT), which can become saturated at higher doses (1-2 g). 
*   **Renal Failure:** Notably, no dosing adjustments are required for patients with renal insufficiency or [[Acute renal failure|renal failure]]. It is not significantly removed by hemodialysis.

**Pharmacokinetic Parameters Table**
| Parameter | Value / Characteristic |
| :--- | :--- |
| **Oral Bioavailability** | 30%-80% (decreases with food) |
| **Protein Binding** | 90%-95.8% |
| **Volume of Distribution (Vd)**| ~0.086 L/kg |
| **Time to Peak Concentration** | 0.5-1.6 hours |
| **Elimination Half-Life (tÂ½)** | 30-60 minutes (approx. 0.70 hours) |

#### Clinical Indications and Dosages
Dicloxacillin is highly effective for localized and mild-to-moderate staphylococcal infections.
*   **Primary Uses:** It is predominantly prescribed for mild to moderate skin and soft-tissue infections. It is also indicated for staphylococcal meningitis.
*   **Dosage Guidelines:** 
    *   *Standard Adult Dose:* 0.25 g to 0.5 g administered orally every 6 hours. 
    *   *Severe Infections:* Dosing may be pushed to 500 mg every 6 hours.

#### Mnemonic for Dicloxacillin 

To remember the key pharmacological features of Dicloxacillin, use the mnemonic **DICLOX**:
*   **D** - **D**osed orally (highly acid-stable)
*   **I** - **I**soxazolyl side chain protects against penicillinase
*   **C** - **C**learance is dual (renal and biliary); no dose adjustment in renal failure
*   **L** - **L**eaves MRSA alive (inactive against methicillin-resistant Staphylococcus aureus)
*   **O** - **O**n an empty stomach for maximum absorption
*   **X** - e**X**tremely high protein binding (>90%)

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
