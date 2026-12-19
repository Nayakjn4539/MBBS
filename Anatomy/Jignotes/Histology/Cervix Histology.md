---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 143
---

# Cervix Histology

### Gross Anatomical Overview of the Cervix

The cervix is the lower, narrower, and more cylindrical part of the [[uterus]]. In an adult, non-pregnant female, it is typically 2.5 cm long. 
*   **Cervical canal**: The narrow cavity within the cervix.
*   **Internal os**: The opening through which the cervical canal communicates with the uterine cavity.
*   **External os**: The opening through which the cervical canal communicates with the [[vagina]].
*   **Portio vaginalis (Ectocervix)**: The lower part of the cervix that projects directly into the vaginal canal.

---

### Histological Zones of the Cervix

Histologically, the cervix is divided into two distinct mucosal regions and an underlying muscle layer.

#### 1. Endocervix (Cervical Canal)
The endocervix lines the cervical canal and possesses the following features:
*   **Lining Epithelium**: It is lined by a [[simple columnar epithelium]] consisting of tall, mucus-secreting cells.
*   **Cervical glands**: The epithelium forms deep infoldings into the underlying tissue, creating complex, branched structures known as cervical glands.
*   **Lamina propria**: The underlying connective tissue is a highly vascular lamina propria, which is richly supplied with [[blood vessels]] and lymphatics.

#### 2. Ectocervix (Portio Vaginalis)
The ectocervix is the vaginal portion of the cervix and is exposed to the acidic environment of the vagina.
*   **Lining Epithelium**: It is lined by a non-keratinized stratified squamous epithelium that is continuous with the vaginal epithelium.
*   **Cellular Content**: The middle and superficial layers of these squamous cells appear clear under a microscope because they contain abundant intracellular glycogen. 
*   **Staining**: Due to the high glycogen content, the ectocervix stains positively (magenta) when treated with the Periodic-acid Schiff reagent (PAS).

#### 3. The Transformation Zone (Squamocolumnar Junction)
*   **Definition**: The precise area where the simple columnar epithelium of the endocervix abruptly changes to the non-keratinized stratified squamous epithelium of the ectocervix.
*   **Clinical Significance**: This highly active transition area is the most common site for the development of cervical dysplasia and cancerous conditions of cervix.

> [!warning] Diagram Alert
> histological section of the cervix showing the transformation zone between the simple columnar epithelium of the endocervix and the non-keratinized stratified squamous epithelium of the ectocervix

---

### Comparison of Endocervix and Ectocervix

| Feature | Endocervix | Ectocervix |
| :--- | :--- | :--- |
| **Epithelium Type** | Simple columnar epithelium | Non-keratinized stratified squamous epithelium |
| **Cell Function** | Mucus secretion | Protection and glycogen storage |
| **Surface Structures** | Deep infoldings forming cervical glands | Smooth surface |
| **PAS Staining** | Negative/Variable | Strongly positive (due to glycogen) |
| **Location** | Lines the cervical canal | Projects into the vagina |

*Mnemonic to remember the epithelial transition:* 
**"Endo is Tall, Ecto is Flat"** 
(Endocervix has tall columnar cells; Ectocervix has flat squamous cells).

---

### Cervical Stroma and Musculature

Beneath the mucosal layers lies the supporting tissue of the cervix:
*   **Fibromuscular Stroma**: Unlike the body of uterus (which is highly muscular), the cervical wall is primarily composed of dense collagenous [[connective tissue]] with a lesser amount of smooth muscle fibers.
*   **Zonal Appearance on MRI**: On T2-weighted MRI, the cervix shows an outer high-signal-intensity cervical stroma (contiguous with the outer myometrium), an inner low-signal-intensity stroma, high-signal-intensity cervical glands, and a very high-signal-intensity cervical canal.

---

### Cervical Secretions and Cyclic Changes

The cervical glands secrete mucus that dynamically changes in quality and consistency in response to the phases of the [[menstrual cycle]]:
1.  **Mid-cycle (Ovulatory phase)**: The mucus becomes thin, watery, and less viscous. This is highly favorable for sperm transport and capacitation.
2.  **Other days of the cycle (Luteal/Follicular)**: The mucus becomes thick, highly viscous, and forms a barrier that is unfavorable for sperm transport and protects against ascending infections.

---

### Clinical Correlations

*   **Nabothian Cyst**: Occurs when the openings of the cervical mucous glands become blocked (often by overlying squamous cells). This results in the retention of mucus secretions and the formation of a benign retention cyst.
*   **Pap smear (Papanicolaou smear)**: A routine cytological screening test. Cervical epithelial cells from the transformation zone are constantly shed (exfoliated) into the vagina. These cells are collected with a spatula or brush, stained, and microscopically examined for early detection of cancerous conditions of cervix.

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
