---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 21
---

# Cervical Mucosa

The cervix is the lower, cylindrical part of the [[uterus]] that connects the uterine body to the [[vagina]]. Histologically and functionally, the cervical mucosa is distinct from the endometrium. It is divided into two main parts: the endocervix and the ectocervix, with a transition zone between them.

> [!warning] Diagram Alert
> Histology of the cervix showing the transition from columnar epithelium of the endocervix to squamous epithelium of the ectocervix at the squamocolumnar junction

### Anatomical Divisions and Histology

The cervical canal is fusiform or spindle-shaped. The mucosa is arranged in folds known as **arbor vitae** (resembling branches of a tree) on the anterior and posterior walls.

#### 1. Endocervix
The endocervical canal is lined by a single layer of **tall columnar epithelium**.
*   **Structure:** These cells have basal nuclei and mucus-containing cytoplasm.
*   **Glands:** The mucosa forms deep invaginations often referred to as "cervical glands," though they are technically clefts/folds rather than true glands. These secrete cervical mucus.
*   **Function:** The primary function is the secretion of mucin, which changes in consistency during the [[menstrual cycle]] to either facilitate or impede sperm transport.

#### 2. Ectocervix (Portio Vaginalis)
The part of the cervix projecting into the vagina is the ectocervix.
*   **Epithelium:** It is lined by **stratified squamous non-keratinized epithelium**.
*   **Structure:** It resembles the vaginal lining and contains glycogen, which is important for maintaining vaginal pH.

#### 3. Squamocolumnar Junction (SCJ) and Transformation Zone
The point where the columnar epithelium of the endocervix meets the squamous epithelium of the ectocervix is the squamocolumnar junction.
*   **Dynamic Nature:** The location of the SCJ varies with age and hormonal status (puberty, pregnancy, menopause).
*   **Transformation Zone:** This is the area between the original SCJ and the new physiological SCJ. It is the site of **squamous metaplasia**, where columnar epithelium is replaced by squamous epithelium.
    *   **Clinical Significance:** This is the most common site for [[cervical intraepithelial neoplasia]] (CIN) and [[Carcinoma of Cervix|cervical cancer]].

### Cervical Mucus Characteristics

The secretion of the cervical mucosa is alkaline (pH 7.8). The physical and chemical properties of cervical mucus change cyclically under the influence of [[estrogen]] and [[progesterone]].

| Feature | Proliferative / Pre-ovulatory Phase (Estrogen Dominant) | Secretory / Luteal Phase (Progesterone Dominant) |
| :--- | :--- | :--- |
| **Amount** | Profuse, watery, and clear | Scanty, thick, and viscid |
| **Elasticity (Spinnbarkeit)** | High (can be stretched up to 10 cm or more) | Low (breaks easily) |
| **Ferning Pattern** | Positive (Fern-like pattern on drying) | Negative (No ferning) |
| **Cellularity** | Low cellularity | High cellularity (leukocytes) |
| **Sperm Penetrability** | Facilitates sperm entry | Impedes sperm entry (hostile) |
| **Function** | Sperm transport and survival | Barrier to sperm and bacteria |

### Pathological Variations and Clinical Correlates

*   **Nabothian Cysts:** These are retention cysts formed when the openings of endocervical glands (clefts) become blocked by the metaplastic squamous epithelium of the transformation zone. They appear as translucent or yellowish nodules on the cervix and are generally benign findings.
*   **Cervical Ectopy (Erosion):** This occurs when the columnar epithelium of the endocervix extends outward onto the ectocervix. It appears as a bright red area around the external os. It is common in pregnancy and women on oral contraceptive pills.
*   **Cervical Polyps:** These are benign, localized overgrowths of the endocervical mucosa. They are often pedunculated, red, and soft, and may cause intermenstrual bleeding or postcoital bleeding.
*   **Cervical Stenosis:** Narrowing or obstruction of the cervical canal, which can lead to haematometra (accumulation of blood) in premenopausal women or hydrometra (accumulation of fluid) in postmenopausal women.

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
