---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 16
---

# Implantation

### Definition and Timing
The process by which the [[blastocyst]] attaches to and penetrates the maternal endometrium is known as implantation. 
*   The process of **interstitial implantation** typically occurs on the **7th day** following [[fertilization]]. 
*   By the **13th day** after fertilization, the blastocyst is completely embedded within the endometrium, which may be marked by minor physiological bleeding.

### Type of Implantation
*   In humans, the blastocyst undergoes a deeper penetration known as **interstitial implantation**.
*   During this process, the blastocyst is completely covered on all sides by the endometrium, which undergoes a specialized transformation to become the **decidua**.

### Biochemical Regulation of Implantation
The success of implantation is heavily dependent on a complex interplay of biochemical signals and immunomodulatory factors synthesized by both the decidua and the developing embryo.
*   **[[Cytokines]]**: Various cytokines, specifically **[[interleukins]]** (IL-3, IL-4, IL-5, IL-6, IL-10, IL-13), play a crucial immunomodulatory role.
*   **Local Peptides**: Growth factors such as **[[Lactogenesis|epidermal growth factor]]** (EGF) and **insulin-like growth factor** (IGF) regulate cellular proliferation and invasion.
*   **[[Prostaglandins]]**: These lipid compounds act locally to mediate vascular and tissue changes necessary for nidation.

### Immunological Aspects and Trophoblast Invasion
Implantation requires a delicate balance between allowing the embryo to invade maternal tissues and preventing excessive, uncontrolled penetration into the uterine wall.
*   Normal implantation depends on the controlled **trophoblastic invasion** of the maternal endometrium and the spiral arteries.
*   **Uterine decidual natural killer cells (uNK cells)** interact with the unique expression of three specific **HLA class I genes** found in the invading **extravillous cytotrophoblasts**.
*   This highly specific immunological cross-talk acts in concert to permit the initial invasion necessary for fetal growth, while subsequently limiting its depth to protect maternal tissues.

### Vascular Changes and Placental Circulation
*   During early implantation, the invading trophoblasts tap into the maternal venous sinuses.
*   Maternal arterial blood does not enter the **intervillous space** until approximately **day 15**.
*   By the **17th day**, the **fetal blood vessels** become functional, establishing the preliminary **[[placental circulation]]**.
*   The fetal-placental circulation is finalized when the embryonic blood vessels successfully connect with the chorionic vessels.

### Clinical Significance: Implantation Bleeding
*   As the blastocyst embeds deeply, there may be increased blood flow into the lacunar spaces at the abembryonic pole.
*   This can lead to the disruption of the lacunae and the extravasation of blood into the endometrial cavity.
*   Clinically, this presents as spotting or slight vaginal bleeding around the **13th day** after fertilization, which often perfectly coincides with the expected day of the woman's following menstrual period.
*   This phenomenon is commonly referred to as the **placental sign**. 
*   *Clinical Catch:* Because this spotting occurs exactly when the next period is due, it can easily mislead the patient and produce confusion in the accurate clinical determination of the expected date of delivery (EDD).

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of events from fertilization to the establishment of the placenta

### Key Events Timeline in Early Reproduction

| Event | Timeline |
| :--- | :--- |
| **Fertilization** | 0 hour |
| **16-cell stage ([[Morula]]) enters uterine cavity** | 4th day |
| **Blastocyst formation** | 5th day |
| **Interstitial implantation occurs** | 7th day |
| **Extravasation of blood (Placental sign)** | 13th day after fertilization |
| **Maternal arterial blood enters intervillous space** | 15th day |
| **Fetal blood vessels become functional** | 17th day |
| **[[Placenta Functions\|Placenta]] fully established / [[Fetal circulation]]** | 21st–22nd day |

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
