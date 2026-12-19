---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH INFORMATION & BASIC MEDICAL STATISTICS
up: 399
---

# Pictogram

### Pictogram (Picture Diagram)

**Definition**
A pictogram is a popular method of presenting statistical data to the "man in the street" and to those who cannot understand orthodox charts or complex tables. It utilizes small pictures or symbols to represent data.

**Key Characteristics**
*   **Symbolism:** It uses small pictures or symbols related to the subject matter to present the data (e.g., a picture of a doctor to represent health workforce).
*   **Scaling:** Each symbol or picture represents a fixed number of items or units (e.g., 1 picture of a person = 1,000 people).
*   **Fractions:** Fractions of a picture are used to represent numbers that are smaller than the value of a whole symbol.
*   **Nature:** In essence, pictograms are a form of bar chart where bars are replaced by strings of pictures.

**Uses and Applications**
*   **Mass Awareness:** It is the best type of diagram for creating mass awareness in the general population.
*   **Low Literacy:** Ideally suited for audiences who are illiterate or have difficulty interpreting traditional graphs like line charts or histograms.
*   **Impact:** It is used to impress the frequency of the occurrence of events to the common man.

**Examples**
1.  **Population per Physician:** A symbol of a doctor is used to represent the number of people served by one doctor in different countries.
2.  **Disease Burden:** Showing the burden of [[HIV  AIDS|HIV/AIDS]] or malaria in developing versus developed countries.

> [!warning] Diagram Alert
> Draw a simple pictogram showing "Population per Doctor". Row 1: "Country A" followed by 5 stick figures of doctors. Row 2: "Country B" followed by 1 stick figure of a doctor. Key: 1 Doctor Figure = 1,000 Doctors.

**Comparison**

| Feature | Description |
| :--- | :--- |
| **Visual Appeal** | Very high; attractive and catchy. |
| **Accuracy** | relatively low; difficult to determine exact numbers, especially with fractions. |
| **Target Audience** | Laypeople, general public, patients. |
| **Data Type** | Discrete data (Countable data). |

**Mnemonic**
To remember the utility of Pictograms: **"PIC"**
*   **P** - **P**opular for the public.
*   **I** - **I**mpress frequency of events.
*   **C** - **C**an't use for precise analysis (only for general trends).

**Clinical Relevance**
In **Community Medicine**, pictograms are essential tools in [[Approaches to Health Education|Health Education]] materials (IEC). They are frequently used in posters and pamphlets to explain dosage of medications (e.g., 1 tablet vs 1/2 tablet) or family planning methods to rural populations where literacy rates may be low.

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
