---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 350
---


# Teratomas in Infancy and Childhood

### Definition and Origin
Teratomas are a type of germ cell tumor derived from totipotent germ cells, which are normally present in the gonads (ovary, testis) or abnormally sequestered in embryonic rests along the midline of the body. 
They are characterized by the presence of recognizable mature or immature cells and tissues representative of more than one germ cell layer, and sometimes all three: ectoderm, mesoderm, and endoderm. These diverse tissue elements are characteristically arranged in a disorganized, helter-skelter fashion.

### Classification Based on Histologic Maturity
The biologic behavior and clinical outcome of these tumors in children are intrinsically tied to their histologic maturity. 
*   **Mature teratomas**: These are benign, well-differentiated cystic lesions containing only fully mature adult-type tissues.
*   **Immature teratomas**: These are lesions of indeterminate potential containing incompletely differentiated, fetal, or embryonic tissues. Their behavior correlates directly with the amount of immature tissue elements present.
*   **Malignant teratomas**: These are unequivocal malignancies, typically presenting as a teratoma admixed with another malignant germ cell tumor component, most commonly an endodermal sinus tumor (also known as a yolk sac tumor). 

> [!warning] Diagram Alert
> flowchart showing classification of childhood teratomas based on histologic maturity and malignant potential

### Epidemiology and Incidence
Teratomas exhibit two distinct peaks in incidence:
1.  **Approximately 2 years of age**: Representing congenital neoplasms.
2.  **Late adolescence or early adulthood**: These lesions may also be of prenatal origin but are characterized by much slower growth.

### Sacrococcygeal Teratomas
This is the most clinically significant teratoma variant in the pediatric age group.
*   **Frequency and Demographics**: They occur with a frequency of 1 in 20,000 to 40,000 live births and are 4 times more common in girls than in boys.
*   **Site Predilection**: They are the most common teratomas of childhood, accounting for 40% or more of all pediatric cases. They characteristically present as large masses near the sacrum and buttocks.
*   **Associated Anomalies**: Approximately 10% of sacrococcygeal teratomas are associated with other [[congenital anomalies]]. These primarily include defects of the hindgut and cloacal region, as well as midline defects such as meningocele and [[Neural Tube defects|spina bifida]].
*   **Prognosis and Age Relationship**:
    *   About 75% of these tumors are mature teratomas with a completely benign clinical course.
    *   Approximately 12% are overtly malignant and highly lethal.
    *   The remaining fraction comprises immature teratomas.
    *   **Age Factor**: The patient's age at presentation is a critical prognostic indicator. Most benign teratomas are observed in younger infants (4 months of age or younger). In contrast, children presenting with malignant teratomas tend to be older.

*Mnemonic to remember the features of Sacrococcygeal Teratomas:*
**SACRUM**
**S**acrococcygeal region is the most common childhood site.
**A**nomalies associated in ~10% cases (hindgut/midline defects).
**C**hildren (females > males) are most affected.
**R**isk of malignancy increases with age (>4 months).
**U**sually mature and benign (75%).
**M**alignant component is typically a yolk sac tumor.

### Morphology

#### Gross Appearance
*   Teratomas range from purely cystic to solid-cystic masses.
*   Benign cystic variants (like the [[dermoid cyst]]) often contain thick, paste-like sebaceous secretions, desquamated [[Keratinocytes|keratin]], and tangled masses of hair.
*   A solid prominence on the inner cyst wall, known as Rokitansky's protuberance, is frequently seen and often contains odd tissue elements like teeth, bone, and cartilage.
*   The presence of solid, fleshy, or necrotic/hemorrhagic areas on the cut surface strongly raises the suspicion of an immature or malignant component.

#### Microscopic Features

| Teratoma Type | Characteristic Histopathology |
| :--- | :--- |
| **Mature teratomas** | Haphazard arrangement of fully differentiated structures. Common components include stratified squamous epithelium with [[sebaceous glands]] and hair follicles (ectoderm); mature cartilage, bone, and smooth muscle (mesoderm); and respiratory epithelium or intestinal epithelium (endoderm). No immature elements are seen. |
| **Immature teratomas** | Tissue resembles fetal or embryonic tissue rather than adult tissue. The presence of immature neuroepithelium (forming primitive rosettes and tubules) is a critical diagnostic hallmark. The histologic grade and prognosis are heavily dependent on the proportion of this immature neuroepithelium. |
| **Malignant teratomas** | Shows mature or immature teratomatous tissues intimately admixed with another overtly malignant germ cell tumor. The most frequent malignant counterpart is the yolk sac tumor, which may display characteristic Schiller-Duval bodies and PAS-positive hyaline globules. |

### Clinical Presentation and Diagnosis
*   Infants usually present with an obvious visible or palpable mass, most notably in the sacrococcygeal region, though they can also arise in the gonads or mediastinum.
*   Diagnosis relies on radiological imaging to assess the extent of the mass (often showing characteristic calcifications or teeth) and histologic examination for definitive grading.
*   In cases where a malignant teratoma contains a yolk sac tumor component, serum levels of [[Alpha Fetoprotein|alpha-fetoprotein]] (AFP) will be markedly elevated and serve as a vital tumor marker for diagnosis, staging, and monitoring response to therapy.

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
