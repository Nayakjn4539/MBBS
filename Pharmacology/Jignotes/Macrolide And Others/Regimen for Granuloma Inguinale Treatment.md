---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1017
---

# Regimen for Granuloma Inguinale Treatment

[[Granuloma inguinale]] (also known as Donovanosis) is a chronic bacterial infection and one of the recognized [[sexually transmitted diseases]]. It is primarily caused by the intracellular pathogen *Klebsiella granulomatis*. Successful management requires a prolonged course of intracellularly active antimicrobial agents, commonly utilizing [[tetracyclines]], macrolides, or [[Fluroquinolones|fluoroquinolones]].

#### Standard Treatment Regimens
The pharmacological treatment must be continued for at least **3 weeks** to ensure complete healing of the genital ulcers and to prevent clinical relapse. The standard recommended regimens involve the oral administration of specific antibiotics.

| Drug Class | Drug Name | Dosage | Route | Frequency & Duration |
| :--- | :--- | :--- | :--- | :--- |
| **Tetracyclines** | **[[Doxycycline]]** | 100 mg | Oral | Twice a day (b.d.) for 3 weeks |
| **Macrolides** | **[[Azithromycin]]** | 1 g | Oral | Once weekly for 3 weeks |
| **Fluoroquinolones** | **[[Ciprofloxacin]]** | 750 mg | Oral | Twice a day (b.d.) for 3 weeks |

> [!warning] Diagram Alert
> Clinical algorithm for the diagnosis and pharmacological management of Granuloma inguinale including timeline for assessing ulcer resolution

#### High-Yield Exam Points
*   **Duration is Key:** Regardless of the specific drug chosen from the treatment protocol, the hallmark of Granuloma inguinale treatment is the **3-week duration**. Therapy may need to be extended if the lesions have not completely healed by the end of this period.
*   **Compliance Advantage:** **Azithromycin** offers the major convenience of **once-weekly dosing**, which can significantly improve patient compliance compared to the twice-daily dosing schedules required for both Doxycycline and Ciprofloxacin.
*   **Pathogen Susceptibility:** While [[sulfonamides]] also possess potent activity against most isolates of *Klebsiella granulomatis*, they are not listed as the primary first-line therapeutic options over the drugs detailed in the standard treatment protocol.

#### Mnemonic for Granuloma Inguinale Drugs
To remember the three main drug options and the crucial duration of treatment for Granuloma inguinale, use the mnemonic **DAC-3**:

*   **D** = **Doxycycline**
*   **A** = **Azithromycin**
*   **C** = **Ciprofloxacin**
*   **3** = All regimens are given for a minimum of **3 weeks**!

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
