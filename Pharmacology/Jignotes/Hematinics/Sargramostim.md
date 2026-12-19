---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 668
---

# Sargramostim

**Overview**
Sargramostim is a recombinant form of human granulocyte-macrophage colony-stimulating factor (GM-CSF). It is classified as a myeloid growth factor and is primarily used as a supportive therapy in hematology and oncology to stimulate the production of specific [[Functions of Blood|white blood cells]] and accelerate bone marrow recovery.

---

#### Mechanism of Action
*   **Target:** Binds to specific cell surface receptors on hematopoietic progenitor cells in the bone marrow.
*   **Action:** Stimulates the proliferation, differentiation, and functional activity of multiple cell lineages, primarily:
    *   [[Leukocyte Classification#Neutrophils|Neutrophils]]
    *   [[Eosinophil Structure and Function|Eosinophils]]
    *   [[Monocytes]]/[[Macrophages]]
*   **End Goal:** Increases the overall absolute neutrophil count (ANC) and accelerates myeloid recovery, thereby reducing the duration and severity of [[neutropenia]].

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of GM-CSF on bone marrow progenitor cells differentiating into both granulocytes and macrophages

---

#### Clinical Indications
Sargramostim is primarily indicated as a prophylactic and therapeutic agent in immunocompromised patients:
*   **Chemotherapy-induced neutropenia:** Used prophylactically to reduce the risk of severe, life-threatening neutropenia and subsequent [[AIDS#Opportunistic Infections|opportunistic infections]] following cytotoxic [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   **Bone marrow transplantation:** Accelerates myeloid engraftment and recovery following autologous or allogeneic bone marrow transplantation.

---

#### Dosage and Administration
*   **Routes:** Can be administered via subcutaneous injection or intravenous infusion.
*   **Timing:** Dosing typically begins **24 to 72 hours** after the completion of chemotherapy.
*   **Monitoring & Duration:** Dosed once daily until the absolute neutrophil count (ANC) reaches a safe threshold, typically between **5,000 to 10,000/μL**. 

| **Parameter** | **Clinical Details for Sargramostim** |
| :--- | :--- |
| **Drug Class** | Colony-stimulating factor (GM-CSF) |
| **Administration** | Subcutaneous route, Intravenous route |
| **Treatment Target** | ANC 5,000 - 10,000/μL |
| **Primary Use** | Prophylaxis against neutropenia |

---

#### Adverse Effects
While generally well-tolerated, the stimulation of the bone marrow and immune system can lead to notable side effects:
*   **Bone pain:** The most common side effect, resulting directly from the rapid expansion of hematopoietic tissue within the rigid medullary cavity.
*   **Flu-like symptoms:** Includes fever, myalgia, and malaise (due to systemic immune stimulation).
*   **Injection site reactions:** Erythema or pain at the site of subcutaneous injection.

---

#### High-Yield Mnemonic
To easily distinguish the two major myeloid growth factors, look at the letters in their names:
*   **SarGraMostim** contains the letters **G** and **M** = **GM-CSF** (Stimulates **G**ranulocytes and **M**acrophages).
*   **FilGrastim** only has a **G** = **G-CSF** (Stimulates **G**ranulocytes only).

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
