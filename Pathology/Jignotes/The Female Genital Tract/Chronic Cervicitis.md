---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 796
---

# Chronic Cervicitis

### Etiology and Pathogenic Organisms
Chronic cervicitis is an extremely common inflammatory condition of the uterine cervix. The inflammation is most frequently caused by a mixture of the normal vaginal flora and specific sexually transmitted pathogens.

*   **Normal Mixed Flora:** streptococci, enterococci (e.g., *E. coli*), and staphylococci.
*   **Specific Pathogens:** gonococci, [[Trichomonas vaginalis]], [[Candida albicans]], [[HSV Infection|herpes simplex]], and [[Human Papilloma Virus|Human papillomavirus]].

### Predisposing Factors
Several physical and hormonal factors can alter the mucosal barrier, predisposing the cervix to chronic inflammation:
*   Sexual intercourse
*   Trauma of childbirth
*   Surgical instrumentation
*   Excess or deficiency of oestrogen

> **Mnemonic for Predisposing Factors of Chronic Cervicitis:**
> **SITE**
> **S** - Sexual intercourse
> **I** - Instrumentation
> **T** - Trauma (childbirth)
> **E** - Estrogen (excess or deficiency)

### Pathology and Morphology

#### Gross Features
The macroscopic appearance of chronic cervicitis is characterized by visible inflammatory changes on the ectocervix.
*   **Eversion:** Eversion of the ectocervix is typically observed.
*   **Mucosal Appearance:** The surface appears hyperaemic, oedematous, and highly granular.
*   **Nabothian cysts:** Also known as retention cysts, these are grossly visible on the surface as pearly grey vesicles. 

#### Microscopic Features (Histopathology)
The diagnosis is heavily reliant on the histological demonstration of chronic inflammatory cells and reactive epithelial changes.
*   **Inflammatory Infiltrate:** There is an extensive subepithelial accumulation of [[lymphocytes]], plasma cells, large mononuclear cells ([[macrophages]]), and occasionally a few [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Follicular cervicitis:** A specific variant where the inflammatory infiltrate organizes into distinct lymphoid follicles.
*   **Squamous metaplasia:** The normal surface epithelium may be replaced by metaplastic squamous cells in response to chronic irritation.
*   **Epidermidisation:** Seen particularly in cases associated with [[uterine prolapse]]; the squamous epithelium of the ectocervix develops surface keratinisation and hyperkeratosis.

> [!warning] Diagram Alert
> microscopic features of chronic cervicitis showing subepithelial lymphocytic infiltrate squamous metaplasia and nabothian cysts

### Clinicopathological Summary

| Feature Category | Description |
| :--- | :--- |
| **Gross Pathology** | Hyperaemic, granular surface; eversion of the ectocervix; pearly grey vesicles (Nabothian cysts). |
| **Cellular Infiltrate** | Predominantly lymphocytes and plasma cells; formation of lymphoid follicles (follicular cervicitis). |
| **Epithelial Changes** | Squamous metaplasia; hyperkeratosis/keratinisation in cases of uterine prolapse (epidermidisation). |
| **Diagnostic Pitfall** | Severe squamous metaplasia and hyperkeratosis can be microscopically mistaken for well-differentiated squamous carcinoma. |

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
