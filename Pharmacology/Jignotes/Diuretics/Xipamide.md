---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 648
---

# Xipamide

**Overview**
*   **Drug Class:** [[Thiazide-like diuretics]]
*   **Related Drugs in Class:** [[Chlorthalidone]], [[Indapamide]], and [[Metolazone]]

**Clinical Indications**
Xipamide is utilized in the management of various cardiovascular and renal conditions:
*   **[[Cardiovascular Diseases|Hypertension]] (HTN)**
*   **[[Edema]]** associated with:
    *   [[Heart failure]] (HF)
    *   Liver cirrhosis
    *   [[Chronic kidney disease]]
    *   [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]
*   **[[Nephrogenic diabetes insipidus]]**
*   **Kidney stones** (specifically those caused by calcium crystals)

> **Mnemonic for Thiazide/Thiazide-like Diuretic Indications: CHEN**
> *   **C**alcium stones (Kidney stones)
> *   **H**ypertension
> *   **E**dema (Heart failure, Liver cirrhosis, Nephrotic syndrome)
> *   **N**ephrogenic diabetes insipidus

**Unique Pharmacological Features**
*   **Efficacy in Renal Impairment:** Along with Metolazone, Xipamide is uniquely **more effective than other [[thiazide diuretics]]** in patients who have reduced [[Renal Function Tests|renal function]].
*   **Regional Availability:** Xipamide is currently **not approved for use in the United States**.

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
