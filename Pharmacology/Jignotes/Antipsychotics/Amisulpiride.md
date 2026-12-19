---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 468
---

# Amisulpiride

# Amisulpride

## Classification and Chemistry
* **Drug Class**: Atypical antipsychotic (second-generation antipsychotic).
* **Chemical Family**: It is a benzamide derivative.

## Therapeutic Uses
While broadly categorized under psychopharmacology as an atypical antipsychotic used for psychiatric conditions, amisulpride has a highly specific, recently approved role in the management of surgical patients:
* **Prevention of PONV**: Used in adults to prevent postoperative nausea and vomiting (PONV). It can be used either as monotherapy or combined with an antiemetic of a different pharmacological class.
* **Treatment of PONV**: Administered to treat active PONV in patients who either received no prophylaxis or who received prophylaxis with a different class of antiemetic agents.

## Dosage and Administration
For surgical and anesthetic applications, amisulpride is administered exclusively via the intravenous route.

| Clinical Indication | Route of Administration | Standard Adult Dose |
| :--- | :--- | :--- |
| **Prevention of PONV** | Intravenous (IV) | Single 5-mg dose |
| **Treatment of PONV** | Intravenous (IV) | Single 10-mg dose |

> [!warning] Diagram Alert
> Flowchart depicting the indications and dosages of Amisulpride for PONV prophylaxis versus treatment in postoperative adult patients

## Contraindications and Precautions
Amisulpride administration must be carefully evaluated due to its cardiovascular and systemic effects. It is strictly contraindicated in the following clinical scenarios:
* Preexisting [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] or cardiac conduction disorders.
* Concomitant use of other drugs known to prolong the [[QT interval]] (e.g., the 5-HT3 antagonist [[ondansetron]]).
* Congestive heart failure.
* Electrolyte abnormalities.
* Renal impairment.

*Mnemonic to remember Amisulpride Contraindications:*
Think **PACER** to remember who *cannot* safely receive this drug:
* **P** - **P**rolonged QT interval risk (Do not mix with drugs like ondansetron)
* **A** - **A**rrhythmias (preexisting) and cardiac conduction disorders
* **C** - **C**ongestive heart failure
* **E** - **E**lectrolyte abnormalities
* **R** - **R**enal impairment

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
