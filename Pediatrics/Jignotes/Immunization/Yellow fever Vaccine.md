---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 178
---

### Yellow Fever Vaccine

**[[Yellow fever]]** is a viral disease caused by an arbovirus, characterized by a medium incubation period of 10 to 21 days. The **yellow fever vaccine** is a critical component of travel medicine and immunization programs to prevent the spread of the disease.

#### Indications and Schedule
*   **Endemic Zones:** The vaccine is highly recommended for individuals traveling to endemic zones, which primarily include regions in **Africa** and **South America**.
*   **Travelers:** For children and adolescents traveling to the **African continent** or other high-risk areas, the vaccine must be prioritized.
*   **Dosage and Timing:** The recommended schedule consists of a **single dose** (1 dose), which must be administered at least **10 days before travel** to ensure adequate immune protection.

| Target Group | Destination | Dose | Timing |
| :--- | :--- | :--- | :--- |
| Travelers (including adolescents) | Africa, South America | 1 dose | 10 days before travel |

#### Contraindications
*   **Egg Allergy:** The yellow fever vaccine must be strictly avoided in children who are specifically allergic to **eggs**. This is an important clinical exception, as most other routine immunizations are not contraindicated in children with general allergic conditions like [[atopic dermatitis]] or [[Acute Eczematous Dermatitis|eczema]].

#### Adverse Effects
*   **Acute Disseminated Encephalomyelitis (ADEM):** While the vaccine is generally safe, it is one of the known vaccines (along with rabies, vaccinia, and measles) that may precipitate ADEM, which is an immune-mediated cerebral inflammation that presents with altered consciousness, convulsions, and multifocal neurological signs.

#### Mnemonic for Yellow Fever Vaccine
Remember the acronym **Y-F-V**:
*   **Y**ellow fever endemic areas (**Africa**, **South America**).
*   **F**orbidden in patients with **egg allergy**.
*   **V**accinate with **1 dose, 10 days** before travel.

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
