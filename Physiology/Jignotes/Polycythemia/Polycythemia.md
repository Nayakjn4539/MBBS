---
status: pending
tags: []
subject: Physiology
topic: Polycythemia
up: 441
---

# Polycythemia

### Definition and General Concept

Polycythemia is traditionally defined as an abnormal increase in the number of red blood cells in the peripheral blood. While the term strictly indicates an increase in all blood cell types, it is predominantly used in clinical practice to represent an elevated [[red cell count]]. 

> [!warning] Diagram Alert
> flowchart showing the broad classification of polycythemia into primary secondary and apparent categories

---

### Classification of Polycythemia

Polycythemia is broadly divided into three main forms based on its underlying pathophysiology and etiology.

#### 1. Primary Polycythemia (Polycythemia Vera)
[[Polycythemia vera]] (also known as polycythemia rubra vera) is a clonal neoplastic disorder originating from hematopoietic stem cells. 

*   **Pathogenesis:** A single stem cell undergoes transformation, acquiring a selective growth advantage. Over time, this transformed cell gradually becomes the major source of all marrow precursors.
*   **Clinical Features:** 
    *   The disease commonly manifests in the 6th decade of life.
    *   **Plethora:** A characteristic ruddy complexion.
    *   **Neurological:** Headache.
    *   **Dermatological:** Pruritus (intense itching).
    *   **Vascular:** Increased risk of [[thrombosis]] and [[Upper GI bleeding|gastrointestinal bleeding]].
*   **Laboratory & Bone Marrow Findings:**
    *   **Blood Smear:** Extremely high erythrocyte count, along with leucocytosis (specifically absolute neutrophilia) and thrombocytosis.
    *   **Bone Marrow:** Characteristically hypercellular with the involvement and overproliferation of all hemopoietic lineages.
*   **Management:**
    *   **Phlebotomy:** The primary acute treatment, involving the removal of approximately 500 ml of blood over a 2 to 4 day period.
    *   **Myelosuppressive drugs:** Medications such as hydroxyurea and [[busulfan]] are prescribed to actively inhibit marrow activity.

#### 2. Secondary Polycythemia (Secondary Erythrocytosis)
These forms of polycythemia are secondary to other conditions or diseases. They occur due to either an appropriate or inappropriate increase in the secretion of [[erythropoietin]].

| Category | Mechanism | Common Causes |
| :--- | :--- | :--- |
| **Appropriate Increase** | Proportionate to the degree of tissue hypoxia | High altitude <br> [[Congenital heart disease]] with right-to-left shunt <br> Chronic pulmonary diseases <br> Chronic smokers <br> Enzyme deficiency in [[red cells]] |
| **Inappropriate Increase** | Autonomous or ectopic secretion of erythropoietin independent of tissue oxygenation | **Renal:** Renal tumors, renal cyst, hydronephrosis <br> **Hepatic:** Liver tumors (mainly hepatocarcinoma) <br> **Neurological:** Brain tumors (cerebellar hemangioma) <br> **Endocrine:** [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]], virilizing ovarian tumors, Bartter syndrome |

> **Mnemonic for Appropriate Secondary Polycythemia Causes: "CHASE"**
> **C**ongenital heart disease (right-to-left shunts)
> **H**igh altitude
> **A**irway/Chronic pulmonary diseases
> **S**moking (Chronic)
> **E**nzyme deficiencies in red cells

#### 3. Apparent (Relative) Polycythemia
Apparent polycythemia is not a true polycythemia; rather, it is a spurious or relative increase in the red cell concentration.
*   **Pathogenesis:** Caused by a decrease in plasma volume rather than a true increase in red cell mass.
*   **Causes:** The most common trigger is dehydration or a major redistribution of body fluid.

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
