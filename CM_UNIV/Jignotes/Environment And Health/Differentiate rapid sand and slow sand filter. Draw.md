---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 451
---

# Differentiate rapid sand and slow sand filter. Draw

### <u>Differences Between Rapid Sand and Slow Sand Filters</u>

The selection of a water filtration system is a critical aspect of environmental sanitation. Below is the exam-ready comparison between the two major filtration methods used in public health:

| **Feature** | **Rapid Sand Filter** (Mechanical) | **Slow Sand Filter** (Biological) |
| :--- | :--- | :--- |
| **Space required** | Occupies very little space. | Occupies a large area. |
| **Rate of filtration** | Highly rapid (200 m.g.a.d. or 3000–6000 L/hr/m²). | Slow (2–3 m.g.a.d. or 100–200 L/hr/m²). |
| **Effective size of sand** | 0.4 – 0.7 mm (coarser). | 0.2 – 0.3 mm (finer). |
| **Preliminary treatment** | Requires chemical coagulation (Alum) and sedimentation. | Plain sedimentation is sufficient. |
| **Washing method** | Cleaned by **back-washing**. | Cleaned by **scraping the sand bed**. |
| **Washing frequency** | Frequent washing required (daily or weekly). | Not required frequently (runs for months). |
| **Mechanism of action** | Essentially *physical* and mechanical. | Both *physical* and *biological* (Schmutzdecke/Vital layer). |
| **Operation** | Requires highly skilled operators. | Less skilled operation needed. |
| **Loss of head allowed** | 6 – 8 feet. | 4 feet. |
| **Removal of turbidity** | Good. | Good. |
| **Removal of colour** | Good. | Fair. |
| **Removal of bacteria** | 98 – 99%. | **99.9 – 99.99%** (Highly efficient). |
| **Suitability** | Best suited for **big cities**. | Best suited for **small towns/villages**. |

**💡 Mnemonic to remember the features of RAPID Sand Filters:**
Just remember the word **"RAPID"**:
*   **R** – **R**ate of filtration is extremely high (200 m.g.a.d).
*   **A** – **A**lum used for preliminary chemical coagulation.
*   **P** – **P**hysical mechanism mainly (lacks the biological vital layer).
*   **I** – **I**ntense skill required for operation.
*   **D** – **D**irt is removed by **back-washing**.

---

### <u>Flow Diagram of a Rapid Sand Filtration Plant</u>

> [!warning] Diagram Alert
> Flowchart of a Rapid Sand Filtration Plant, depicting raw water moving through coagulation, mixing, flocculation, sedimentation, sand filtration, and terminal chlorination into clear water storage.

The sequential steps involved in the purification of water by a rapid sand filter are as follows:

1.  **Raw Water Inlet:** Unpurified surface water enters the system.
2.  **Addition of Coagulant:** Chemical coagulants, typically *Alum* (5-40 mg/L), are added to the raw water.
3.  **Rapid Mixing Chamber:** Violent agitation ensures quick and thorough dissemination of the alum throughout the bulk of the water.
4.  **Flocculation Chamber:** Slow and gentle stirring (using mechanical paddles for about 30 minutes) creates a thick, copious, white flocculant precipitate of aluminium hydroxide.
5.  **Sedimentation Tank:** The flocculent precipitate (carrying impurities and bacteria) is allowed to settle down at the bottom as sludge. Water is detained here for 2-6 hours, removing at least 95% of the floc.
6.  **Rapid Sand Filter Bed:** The partly clarified water passes through the filter box (containing supernatant water, sand bed, and graded gravel support) where remaining suspended impurities and bacteria are held back.
7.  **Disinfection (Chlorination):** The filtered water is treated with chlorine to destroy the remaining pathogenic organisms and provide a residual protective effect.
8.  **Clear Water Storage:** The fully treated, safe, and wholesome water is stored and subsequently pumped into the distribution system for consumption.

**🩺 Public Health & Clinical Relevance:**
Because Rapid Sand Filters only remove *98–99%* of bacteria, they cannot guarantee 100% safety against lethal waterborne pathogens like *Vibrio cholerae*, *Salmonella typhi*, or *Hepatitis A and E* viruses. Therefore, **post-filtration chlorination is absolutely mandatory** to prevent massive outbreaks of gastroenteritis and enteric fevers in urban communities. Ensure free residual chlorine of 0.5 mg/L for 1 hour of contact time before consumption.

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
