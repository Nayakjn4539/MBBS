---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1191
---

# Secnidazole

Secnidazole is a 5-nitroimidazole derivative and a potent mixed amebicide. It is a congener of [[metronidazole]] and shares the exact same [[Halogens as disinfectant#Antimicrobial Spectrum|antimicrobial spectrum]] and clinical potency. 

#### Pharmacokinetics
*   **Absorption:** Absorption is rapid and complete following oral administration.
*   **Metabolism & Half-life:** The metabolism of secnidazole is significantly slower compared to metronidazole, resulting in an extended plasma half-life (t½) of 17 to 29 hours.
*   **Duration of Action:** Because of this prolonged half-life, after 48 hours of administering a single 2 g dose, the plasma concentration of the drug may still remain within the therapeutic range (above the minimum inhibitory concentration against sensitive organisms).

> [!warning] Diagram Alert
> Line graph comparing the plasma concentration over time between metronidazole and secnidazole, highlighting secnidazole's prolonged therapeutic window above the MIC

#### Clinical Uses & Dosage
Thanks to its highly favorable pharmacokinetic profile, secnidazole offers the distinct advantage of single-dose therapy for several protozoal and bacterial conditions, which drastically improves patient compliance.

| Indication | Recommended Dosage |
| :--- | :--- |
| Mild [[intestinal amoebiasis]] | 2 g single dose (Children: 30 mg/kg) |
| [[Giardiasis]] | 2 g single dose (Children: 30 mg/kg) |
| Trichomonas vaginitis | 2 g single dose |
| Nonspecific [[bacterial vaginosis]] | 2 g single dose |
| Acute amoebic dysentery | 0.5 g TDS (three times daily) for 5 days |

*Note: For the management of invasive [[amoebiasis]], treatment with systemically active [[nitroimidazoles]] should subsequently be followed by a luminal amebicide to eradicate any surviving cysts in the colon.*

#### Adverse Effects
*   The overall adverse effect profile is extremely similar to that of metronidazole.
*   **Incidence:** Undesirable effects are reported to occur in only about 2–10% of patients.

#### Commercial Preparations 
*   **SECNIL, SECZOL:** Available as 0.5 g and 1.0 g tablets.
*   **NOAMEBA-DS:** Available as 1.0 g tablets.

***

**Mnemonic:**
To remember the major single-dose indications for **SEC**nidazole, just remember that it works in a **SEC** for **BAT-G**:
*   **B**acterial vaginosis
*   **A**moebiasis (mild intestinal forms)
*   **T**richomoniasis
*   **G**iardiasis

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
