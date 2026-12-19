---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 938
---

# Acid resistant alternatives to Penicillin-G

### [[Phenoxymethyl penicillin]] (Penicillin V)

Penicillin V is the primary acid-resistant alternative to **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]** (**PnG**). Unlike Penicillin G, which is rapidly destroyed by gastric acid and must be administered parenterally, Penicillin V is acid-stable and specifically formulated for oral administration. 

#### Pharmacokinetics
*   **Route of Administration:** Oral
*   **Absorption:** Much better oral absorption compared to Penicillin G due to its stability in the acidic environment of the stomach. 
*   **Peak Blood Level:** Reached within 1 hour of administration.
*   **Plasma Half-life (t½):** 30–60 minutes.
*   **Limitation:** It attains very low plasma concentration relative to parenteral Penicillin G, restricting its use to milder infections.

#### Antimicrobial Spectrum
The [[Tobramycin#Antibacterial Spectrum|antibacterial spectrum]] of Penicillin V is practically identical to that of Penicillin G, with a few critical exceptions:
*   It is roughly **1/5th as active** against *Neisseria* species.
*   It is less effective against other gram-negative bacteria and anaerobic organisms.

#### Therapeutic Uses
Because it cannot achieve high blood levels and has slightly weaker efficacy against certain organisms, **Penicillin V** cannot be depended upon for severe or life-threatening infections. Its clinical use is restricted to mild-to-moderate infections.

**Key Indications:**
1.  **[[Streptococcal pharyngitis]]**
2.  **Sinusitis**
3.  **[[Otitis media]]**
4.  **[[Rheumatic fever]] prophylaxis:** Used when an oral drug must be selected for long-term prevention.
5.  **Mild [[pneumococcal infections]]**
6.  **Trench mouth** (also known as acute necrotizing ulcerative gingivitis or ANUG).

> **Mnemonic for Penicillin V Uses:** **SPORT** 
> *   **S**treptococcal pharyngitis / **S**inusitis
> *   **P**neumococcal infections (mild)
> *   **O**titis media
> *   **R**heumatic fever prophylaxis
> *   **T**rench mouth

#### Dosage and Administration
The dosages are typically administered at 6-hourly intervals:

| Patient Age Group | Recommended Dose (Given 6 hourly) |
| :--- | :--- |
| **Adults** | 250–500 mg |
| **Children** | 125–250 mg |
| **Infants** | 60 mg |

*(Note: 250 mg of Penicillin V is equivalent to 400,000 Units or 4 lac U).*

#### Common Preparations
*   **CRYSTAPEN-V:** 125 mg, 250 mg tablets; 125 mg/5 ml dry syrup (for reconstitution).
*   **PENIVORAL:** 65 mg, 130 mg tablets.

> [!warning] Diagram Alert
> Flowchart comparing the enteral absorption pathway of Penicillin G versus Penicillin V, highlighting the destruction of Penicillin G by gastric acid and the successful systemic absorption of Penicillin V.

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
