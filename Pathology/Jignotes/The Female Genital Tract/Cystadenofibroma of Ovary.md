---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 818
---

# Cystadenofibroma of Ovary

### Classification and Histogenesis
*   **Origin:** Arises from the coelomic epithelium (surface epithelium) that covers the surface of the ovary and the underlying multipotent ovarian stroma. 
*   **Category:** It is categorized under **Surface epithelial-stromal tumors**, which constitute the vast majority (65-75%) of all ovarian neoplasms.
*   **Nature:** It is a benign neoplasm characterized by the prominent proliferation of both epithelial and stromal components.

*(Note: While the provided sources extensively cover the broad classification of ovarian surface epithelial tumors, specific microscopic and macroscopic details of the cystadenofibroma variant have been supplemented from general pathology knowledge for complete exam readiness. You may want to independently verify these specific morphological details.)*

> [!warning] Diagram Alert
> flowchart showing the classification of ovarian surface epithelial-stromal tumors highlighting the position of cystadenofibromas

### Morphological Variants
Depending on the specific line of epithelial differentiation, a cystadenofibroma can be subclassified into:
1.  **Serous cystadenofibroma** (Most common) – lined by ciliated, tubal-type columnar cells.
2.  **Mucinous cystadenofibroma** – lined by tall columnar, mucin-secreting cells (endocervical or intestinal type).
3.  **Endometrioid cystadenofibroma** – lined by endometrium-like tubular glands.
4.  **Clear cell cystadenofibroma** – lined by glycogen-rich, clear, or hobnail cells.
5.  **Brenner tumor** – conceptually similar as it contains a dense fibromatous stroma, but features nests of transitional-type epithelium.

### Gross Pathology
*   **Size:** Variable, ranging from a few centimeters to massive, palpable pelvic masses.
*   **Appearance:** Characteristically displays a highly structured mixture of solid and cystic components.
*   **Cut Surface:** The solid areas are typically firm, rubbery, and grayish-white (owing to the dense fibrous stroma), interspersed with single or multiple cystic spaces containing clear serous or thick mucinous fluid.
*   **Surface Projections:** Short, broad, tough, and fibrous papillary projections may be seen protruding into the cystic cavities. These are distinctly firmer than the soft, friable papillae seen in malignant carcinomas.

### Microscopic Pathology
The defining histopathological hallmark is the biphasic, benign proliferation of both epithelial and stromal elements:
*   **Epithelial component:** Consists of benign glandular or cystic structures lined by a single layer of well-oriented, non-atypical epithelial cells. There is *no* true multilayering, significant nuclear atypia, or stromal invasion.
*   **Stromal component:** Consists of abundant, dense, collagenous connective tissue containing bland spindle cells (fibroblasts). The stroma is highly cellular and closely mirrors native, normal ovarian stroma.
*   **Psammoma bodies:** Concentric calcifications may occasionally be present, especially within the serous variants.

| Feature | Description in Cystadenofibroma |
| :--- | :--- |
| **Architecture** | Biphasic: Cysts or glands embedded in a dense, expansive stroma |
| **Epithelium** | Single layer, uniform, benign (often ciliated/tubal type) |
| **Stroma** | Abundant, fibrotic, cellular spindle cells |
| **Atypia & Mitoses**| Absent or negligible |
| **Invasion** | Completely absent |

### Clinical Features
*   **Age Group:** Most frequently encountered in perimenopausal or postmenopausal women (typically occurring in the 4th to 6th decades of life).
*   **Presentation:**
    *   Often completely asymptomatic and discovered incidentally on routine pelvic ultrasonography.
    *   Symptomatic patients may present with a palpable pelvic mass, abdominal distension, or vague abdominal discomfort due to compression of adjacent structures.
    *   **Complications:** Due to their often solid, weighty nature, they can act as a fulcrum for ovarian torsion, leading to acute, severe pelvic pain necessitating emergency intervention.
*   **Tumor Markers:** Generally not associated with significant or diagnostic elevations in serum [[Mucinous tumours of ovary#Tumor Markers|tumor markers]] like CA-125, unless the mass is massive or causes peritoneal irritation.

### Prognosis and Treatment
*   **Behavior:** Completely benign clinical course. Malignant transformation into a cystadenofibrocarcinoma is exceedingly rare.
*   **Treatment:** Surgical excision via cystectomy (sparing normal ovarian tissue in younger patients) or oophorectomy is curative.
*   **Recurrence:** Recurrence is extremely rare provided the tumor is completely excised.

### Mnemonics
Remember the **"CAFÉ"** characteristics for quick recall:
*   **C** - **Cystic spaces** lined by benign epithelium
*   **A** - **Asymptomatic** (usually) or presents as an **Adnexal mass**
*   **F** - **Fibrous stroma** (abundant, tough, and dense)
*   **E** - **Excellent prognosis** (entirely benign)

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
