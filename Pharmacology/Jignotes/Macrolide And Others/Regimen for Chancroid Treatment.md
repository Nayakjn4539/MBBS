---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1018
---

# Regimen for Chancroid Treatment

### Treatment Regimen for [[Chancroid]]

Chancroid is a bacterial infection and one of the common [[Sexually transmitted diseases]] that presents with painful genital ulcers. The pharmacological management primarily relies on Macrolide antibiotics, with alternative options available from other antibiotic classes. 

#### Primary Macrolide Therapy
*   **[[Azithromycin]]**: A highly curative macrolide used as the primary first-line agent. A single 1.0 g oral dose is highly effective and ensures excellent patient compliance. 

#### Alternative Therapies
For patients with contraindications to macrolides or in cases of resistance, alternative agents are utilized:
*   **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]**: A third-generation cephalosporin administered via intramuscular injection. It can also be combined with Azithromycin in specific clinical scenarios (such as concurrent infections like PPNG urethritis). 
*   **[[Ciprofloxacin]]**: A fluoroquinolone administered orally over a multi-day course. 

> [!warning] Diagram Alert
> pharmacological management and drug selection algorithm for chancroid

### Standard Dosage Guidelines

The accepted treatment regimens for Chancroid are summarized below:

| Drug Class | Drug Name | Dosage & Route | Frequency & Duration |
| :--- | :--- | :--- | :--- |
| **Macrolide** | Azithromycin | 1 g Oral | Single dose |
| **Cephalosporin** | Ceftriaxone | 250 mg I.M. | Single dose |
| **Fluoroquinolone** | Ciprofloxacin | 500 mg Oral | b.d. (twice daily) for 3 days |

### Mnemonic for Chancroid Treatment
To easily remember the three main antibiotics used to treat Chancroid, use the acronym **ACC**:
*   **A** – **Azithromycin** (1 g, Oral, Single dose)
*   **C** – **Ceftriaxone** (250 mg, IM, Single dose)
*   **C** – **Ciprofloxacin** (500 mg, Oral, 3 days)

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
