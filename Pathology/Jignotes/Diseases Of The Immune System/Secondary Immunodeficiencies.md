---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 185
---

# Secondary Immunodeficiencies

### Secondary (Acquired) Immunodeficiencies

**Definition and Overview**
Secondary immunodeficiencies (also known as acquired immunodeficiencies) arise from an acquired suppression of the immune system rather than a genetic or developmental abnormality. They manifest clinically by an increased susceptibility to newly acquired infections or the reactivation of latent infections. As a group, secondary immune deficiencies are significantly more common than [[primary immunodeficiencies]] (which are of genetic origin).

**Etiology (Causes)**
The suppression of the immune system in these disorders can be triggered by a wide variety of systemic conditions, medical interventions, and infections:
*   **Iatrogenic Causes:** Medical treatments such as [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] or [[radiation therapy]] for [[Molecualr Basis of Cancer|cancer]], as well as immunosuppressive drugs administered to prevent [[Keratoplasty#Graft Rejection|graft rejection]] or to treat [[autoimmune diseases]].
*   **Infections:** Severe or chronic infection can exhaust or destroy immune cells. The most devastating and serious example is [[acquired immunodeficiency syndrome]] (AIDS), caused by the [[human immunodeficiency virus]] (HIV).
*   **Nutritional and Metabolic:** [[Integrated Child Development Services\|Malnutrition]], [[Diabetes Mellitus|diabetes]], and other metabolic diseases severely impair immune function.
*   **Malignancy:** Cancer, particularly hematopoietic tumors that involve the bone marrow (such as [[Leukemia|leukemias]]), crowds out normal immune progenitor cells.

> [!warning] Diagram Alert
> Flowchart detailing the major causes of secondary immunodeficiencies mapping to their specific pathogenic mechanisms affecting the innate and adaptive immune systems

### Pathogenic Mechanisms

The underlying mechanisms of secondary immunodeficiencies generally fall into three major categories based on how they disrupt the normal immune response.

| Mechanism of Immunodeficiency | Associated Clinical Conditions |
| :--- | :--- |
| **Defective lymphocyte maturation** | Bone marrow damage from radiation therapy or chemotherapy; marrow space replacement by tumors (e.g., leukemias). |
| **Inadequate immunoglobulin synthesis** | Severe malnutrition leading to protein-calorie deficits. |
| **Lymphocyte depletion** | Cytotoxic immunosuppressive drugs; severe systemic infections targeting lymphocytes (e.g., [[HIV  AIDS\|HIV infection]]). |

### The Prototype: Acquired Immunodeficiency Syndrome (AIDS)
[[AIDS]] represents the most severe and clinically significant secondary immunodeficiency. 
*   **Pathogen:** It is caused by [[HIV  AIDS|HIV]], an RNA retrovirus that primarily targets the immune system and the [[central nervous system]].
*   **Pathogenesis:** The hallmark of the disease is a profound immune deficiency affecting [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]. This is chiefly the result of the viral infection and subsequent destruction of CD4+ T cells (helper T cells). 
*   **Cellular Targets:** HIV has a selective tropism for cells possessing the CD4 molecule receptor, which includes CD4+ T cells, monocyte-macrophages, microglial cells, and [[dendritic cells]]. The massive depletion of CD4+ T cells leads to a complete collapse of host defenses, making the patient highly susceptible to life-threatening [[AIDS#Opportunistic Infections|opportunistic infections]] and secondary neoplasms.

> **Mnemonic for Causes of Secondary Immunodeficiencies:**
> To easily remember the common culprits, think of the acronym **MAC DISH**:
> *   **M**alnutrition
> *   **A**utoimmune therapies (immunosuppressive drugs)
> *   **C**ancer (leukemias infiltrating bone marrow)
> *   **D**iabetes and other metabolic diseases
> *   **I**rradiation (radiation therapy)
> *   **S**evere chronic infection
> *   **H**IV / AIDS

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
