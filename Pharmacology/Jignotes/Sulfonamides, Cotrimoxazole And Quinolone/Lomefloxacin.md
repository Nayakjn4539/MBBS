---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 930
---

# Lomefloxacin

**Lomefloxacin** is a second-generation difluorinated fluoroquinolone antibiotic. Due to its specific side effect profile, its clinical use has become highly restricted globally. 

#### Spectrum of Activity
* It exhibits enhanced activity against several gram-negative bacteria.
* It is also highly active against [[Chlamydia Trachomatis|Chlamydia]] species.

#### Pharmacokinetics
* A key pharmacokinetic characteristic of Lomefloxacin is its notably long plasma half-life (t½), which historically allowed for less frequent dosing.

#### Adverse Effects
The clinical utility of Lomefloxacin is severely limited by two major adverse effects:
* **Phototoxicity**: It has a significantly higher incidence of causing severe skin reactions upon exposure to sunlight compared to other quinolones.
* **Cardiotoxicity**: It causes Q-T prolongation on the electrocardiogram (ECG), which can predispose patients to life-threatening [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].

#### Clinical Status and Availability
* **Global Status:** Because of the high incidence of phototoxicity and Q-T prolongation, Lomefloxacin has been withdrawn from the market in the United States and several other countries.
* **Status in India:** It remains available in India, though it is very infrequently prescribed in modern clinical practice.

#### Preparations and Brand Names
Where available, it is formulated for both systemic and local administration:
* **Oral Formulations:** 400 mg tablets (Common brand names: *LOMEF-400*, *LOMEDON*, *LOMADAY*).
* **Ophthalmic Formulations:** 0.3% eye drops (Common brand names: *LOMIBACT*, *LOX*).

> [!warning] Diagram Alert
> Chemical structure of lomefloxacin highlighting its difluorinated quinolone ring

#### Mnemonic for Lomefloxacin
To easily recall the most testable facts about this drug, remember the word **LOME**:
* **L** – **L**ong plasma half-life
* **O** – **O**cular preparations available (e.g., *LOX* eye drops)
* **M** – **M**ore phototoxicity (major reason for withdrawal)
* **E** – **E**CG changes (Q-T prolongation)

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
