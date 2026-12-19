---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 185
---

# Breast - Galactocoele

### Definition

A **galactocoele** is a retention cyst of the breast containing milk. It is essentially a milk-filled cyst that forms due to the obstruction of a lactiferous duct.

### Aetiology and Incidence

- **Timing:** It typically occurs during [[Physiology of Lactation|lactation]] or shortly after the cessation of lactation (weaning).
- **Mechanism:** Blockage of a milk duct causes milk to accumulate, leading to cystic dilation.

### Clinical Features

The diagnosis is largely clinical, supported by the history of lactation.

- **Site:** Usually located in the **subareolar region**.
- **Symptoms:** Presents as a painless lump in the breast.
- **Signs:**
  - **Surface:** Smooth.
  - **Consistency:** Soft to cystic. Occasionally firm if the contents become inspissated (thickened).
  - **Tenderness:** Usually **nontender**.
  - **Mobility:** The swelling is **mobile**.
  - **Transillumination:** Unlike hydroceles, these generally do not transilluminate clearly due to the thick nature of milk.

### Complications

- **Secondary Infection:** The cyst can become infected, leading to the formation of an acute breast abscess.
- **Calcification:** Long-standing galactocoeles may undergo calcification of the wall (Soap bubble appearance on imaging).

### Differential Diagnosis

- [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]]
- Breast abscess (if painful/tender)
- Carcinoma breast (cystic variants)
- Tubercular mastitis
- Phylloides tumour

### Investigations

- **Fine Needle Aspiration Cytology (FNAC):** This is both diagnostic and therapeutic. Aspiration yields **milk** (milky white fluid).
- **Ultrasound Breast:** Shows a well-defined cystic lesion. Internal echoes may be seen due to the fat/protein content of the milk.
- **Mammography:** Rarely needed in lactating women, but if done, may show a radiolucent lesion (due to high fat content) or a fluid level (milk-fat level).

> [!warning] Diagram Alert
> Drawing showing the cross-section of a breast with a dilated lactiferous duct forming a cyst behind the nipple

### Treatment

1.  **Aspiration:** Simple aspiration is often sufficient for diagnosis and initial management.
2.  **Excision:** If the cyst refills repeatedly or is thick-walled/residual, surgical excision of the cyst is the definitive treatment.
3.  **Antibiotics:** Required only if secondary infection/abscess formation occurs.

---

### Mnemonic

**MILK**

- **M**obile, Mass in subareolar region
- **I**nfection is a complication
- **L**actation (occurs during or after)
- **K**yst (Cyst) containing Milk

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
