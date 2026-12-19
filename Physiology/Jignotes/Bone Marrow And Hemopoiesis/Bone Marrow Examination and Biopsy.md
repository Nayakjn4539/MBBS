---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 410
---

# Bone Marrow Examination and Biopsy

### **[[Acute Lymphoblastic Leukemia#Bone Marrow Examination|Bone Marrow Examination]]**

Bone marrow examination is a crucial diagnostic tool indicated for complex hematological disorders and malignant conditions that require detailed analysis of the cellularity and functional activity of the bone marrow. 

#### **Types of Assessments**
When examining a bone marrow smear, the following parameters are systematically evaluated:
*   **Cellularity** of the marrow (classified as normocellular, hypercellular, or hypocellular).
*   **Myeloid-Erythroid ratio** (The normal M/E ratio is 3:1).
*   State of **[[erythropoiesis]]**, **myelopoiesis**, and **megakaryopoiesis**.
*   Number of **[[lymphocytes]]** (normal, increased, or abnormal) and **plasma cells**.
*   Presence of abnormal or foreign cells: Metastatic tumor cells, parasites (such as [[malaria]] or [[Leishmania donovani]] / LD bodies), or fungal cells.
*   **Iron stores**, which are evaluated using the Persian blue reaction (assessed as normal, increased, or decreased).

#### **Indications for Bone Marrow Examination**
The usual clinical indications for performing a bone marrow examination include:
1.  **Anemias**: Specifically [[aplastic anemia]], refractory anemias, and [[megaloblastic anemia]].
2.  **Aleukemic leukemia**.
3.  **[[Myelofibrosis]]** and **myelosclerosis**.
4.  **[[Multiple myeloma]]**.
5.  **[[Agranulocytosis]]**.
6.  **Thrombocytopenic purpura**.
7.  Assessment of **iron stores**.
8.  Therapeutic purposes, such as **[[Bone Marrow Examination and Biopsy|bone marrow transplantation]]**.

> **Mnemonic for Indications: "MAMMA, T A P!"**
> *   **M** - Multiple myeloma
> *   **A** - Aplastic anemia / Agranulocytosis
> *   **M** - Megaloblastic anemia
> *   **M** - Myelofibrosis / myelosclerosis
> *   **A** - Aleukemic leukemia
> *   **T** - Therapeutic (Bone marrow transplantation)
> *   **A** - Assessment of iron stores
> *   **P** - [[Hemorrhagic Disorders|Purpura]] (Thrombocytopenic purpura)

---

### **Procedures for Bone Marrow Examination**
Examination is usually accomplished via two primary methods: needle aspiration and bone marrow trephine biopsy.

#### **1. Bone Marrow Aspiration**
*   A relatively safe and easy procedure performed under local anesthesia.
*   An aspiration needle is introduced into the center of the marrow cavity, and approximately 1 ml of marrow content is aspirated.
*   The aspirated sample is examined by preparing a stained smear using Romanowsky dyes or May-Grünwald-Giemsa stain.
*   **Needle Used:** The commonly used tool is the **Salah Needle**, which features a specialized provision for adjusting the depth of penetration into the marrow.

| Patient Age Group | Preferred Sites for Bone Marrow Aspiration |
| :--- | :--- |
| **Adults** | - **Sternum** (sternal puncture at the mid-manubrium sterni; commonest procedure) <br> - **Iliac crest** (posterior-superior or anterior-superior iliac spine) <br> - **Spinous process** of the lumbar vertebra (used if sternum fails or is contraindicated) |
| **Children** | - **Iliac crest** (specifically the posterior spine region) |
| **Infants** | - Upper end of the **tibia** |

#### **2. Bone Marrow Biopsy (Trephine Biopsy)**
*   Performed using a specialized biopsy needle to extract a solid core of tissue.
*   The anatomical sites for biopsy are identical to those used for needle aspiration.
*   *Clinical Note:* A biopsy is a more tedious procedure and carries a relatively higher risk compared to simple aspiration.

> [!warning] Diagram Alert
> Sites for bone marrow aspiration highlighting the sternum, posterior-superior iliac spine, and upper end of tibia in different age groups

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
