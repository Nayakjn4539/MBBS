---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 808
---

# Stromal Tumours of Endometrium

*Disclaimer: Detailed specifics regarding Stromal Tumours of the Endometrium are external to the provided reference materials. Independent verification of this information is recommended, as it is drawn from general pathological expertise. General characteristics of uterine sarcomas, however, are supported by the text.*

### Classification of Endometrial Stromal Tumours
Primary uterine sarcomas are overall less common than tumours arising from smooth muscle tissue (like leiomyomas). Endometrial stromal tumours represent a unique subset of these neoplasms that arise from the stromal cells of the endometrium (the connective tissue framework supporting the endometrial glands). They are broadly classified based on their margin status, cytological atypia, and mitotic activity:
1. **Endometrial stromal nodule (ESN)**: Benign.
2. **Low-grade endometrial stromal sarcoma (LG-ESS)**: Malignant, indolent course.
3. **High-grade endometrial stromal sarcoma (HG-ESS)**: Malignant, aggressive course.
4. **Undifferentiated uterine sarcoma (UUS)**: Highly aggressive, lacks specific stromal differentiation.

### Clinical Features
* **Age**: Typically presents in perimenopausal or postmenopausal women, often in the 4th to 6th decades of life.
* **Presentation**: Patients commonly present with abnormal uterine bleeding, pelvic pain, and a palpable pelvic mass (often clinically mistaken for a uterine leiomyoma).
* **Prognosis**: ESN is completely cured by simple hysterectomy. LG-ESS has a tendency for late recurrences (sometimes decades later). HG-ESS and UUS have a very poor prognosis with early dissemination.

### Gross Pathology
| Tumour Type | Gross Appearance |
| :--- | :--- |
| **Endometrial stromal nodule** | Well-circumscribed, fleshy, yellow-to-tan solitary mass confined to the endometrium or superficially pushing into the myometrium. |
| **Endometrial stromal sarcoma** | Poorly demarcated, fleshy, yellow-tan mass. Classically exhibits **worm-like plugs** extending into the myometrium and permeating large lymphovascular spaces. |

> [!warning] Diagram Alert
> gross and microscopic features of endometrial stromal sarcoma showing worm-like myometrial invasion and prominent spiral arterioles

### Microscopic Pathology
The diagnostic hallmark of classic low-grade tumours is their striking resemblance to the stroma of the normal proliferative phase endometrium.

#### 1. Endometrial Stromal Nodule (ESN)
* **Architecture**: Well-circumscribed with pushing, non-infiltrative margins.
* **Cytology**: Composed of uniform, small, bland cells with scant cytoplasm and round-to-oval nuclei.
* **Vascularity**: Abundant prominent, small, thick-walled spiral arterioles evenly distributed throughout the tumour network.
* **Mitoses**: Infrequent. Complete absence of lymphovascular invasion.

#### 2. Low-Grade Endometrial Stromal Sarcoma (LG-ESS)
* **Architecture**: Cells are cytologically identical to ESN but exhibit **destructive infiltrative margins** into the myometrium (often separating muscle fibres in a "tongue-like" fashion).
* **Vascularity**: Extensive lymphovascular invasion is a defining diagnostic feature.
* **Cytology**: Mild atypia, extremely uniform cells.
* **Mitoses**: Usually low (< 3 mitoses per 10 HPF).

#### 3. High-Grade Endometrial Stromal Sarcoma (HG-ESS)
* **Architecture**: Destructive myometrial invasion.
* **Cytology**: High-grade nuclear atypia, pleomorphism, and prominent nucleoli. Cells lose the classic resemblance to normal proliferative endometrial stroma.
* **Mitoses**: High mitotic rate (often >10 mitoses/10 HPF) with frequent atypical forms.
* **Necrosis**: Extensive tumour necrosis is commonly seen.

### Immunohistochemistry (IHC) and Molecular Genetics
Proper diagnosis often requires IHC and cytogenetic profiling to distinguish these from cellular leiomyomas or other sarcomas.

* **LG-ESS & ESN**:
  * **Positive markers**: Strongly and diffusely positive for **CD10**, Estrogen Receptor (ER), and Progesterone Receptor (PR).
  * **Genetics**: Often harbors the **JAZF1-SUZ12 gene fusion** (t(7;17)).
* **HG-ESS**:
  * **Positive markers**: Cyclin D1, c-KIT. Often negative or weakly positive for CD10, ER, and PR.
  * **Genetics**: Frequently associated with **YWHAE-NUTM2 gene fusion** (t(10;17)).

### Mnemonic
To remember the key histological features of classic endometrial stromal tumours (ESN and LG-ESS):
**S-T-R-O-M-A**
* **S**mall uniform cells
* **T**ongue-like myometrial infiltration (in Sarcoma)
* **R**esembles proliferative endometrium
* **O**val nuclei
* **M**itoses are low (in low-grade subtypes)
* **A**rterioles (prominent spiral arterioles)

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
