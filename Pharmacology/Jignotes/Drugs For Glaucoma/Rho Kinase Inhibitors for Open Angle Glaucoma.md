---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 114
---

# Rho Kinase Inhibitors for Open Angle Glaucoma

### **Rho Kinase Inhibitors in Open-Angle Glaucoma**

**Rho kinase inhibitors** represent a novel class of ophthalmic drugs primarily targeted at reducing intraocular pressure by directly acting on the outflow tracts of the eye. 

#### **Mechanism of Action**
*   **Normal Physiology:** The Rho-kinase enzyme plays a crucial role in regulating the cellular cytoskeleton, promoting the contraction of smooth muscles and the trabecular meshwork inside the eye.
*   **Pharmacological Inhibition:** By inhibiting the Rho-kinase enzyme, these drugs induce the relaxation of the trabecular meshwork.
*   **Therapeutic Effect:** This relaxation directly expands the conventional drainage pathway, leading to a significant increase in the trabecular outflow of aqueous humour. The enhanced drainage successfully lowers the intraocular pressure.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Netarsudil blocking Rho-kinase, leading to trabecular meshwork relaxation and subsequent increased aqueous outflow

#### **Clinical Agents and Indications**
While multiple Rho kinase inhibitors exist, they are utilized across highly varied clinical domains based on their specific formulations and systemic vs. local effects. 

*   **Netarsudil**: The specific ophthalmic agent in this class. Administered as topical eye drops, it targets the trabecular meshwork and is exclusively indicated for the management of **open-angle glaucoma** and ocular hypertension.

*For comparative and exam purposes, it is important to distinguish Netarsudil from other systemic Rho kinase inhibitors:*
*   **Fasudil**: Causes prominent vasodilation and is utilized in the management of angina.
*   **Belumosudil**: Targets [[T Cells|T-cells]] to cause [[immunosuppression]] and is indicated for the treatment of graft versus host disease.

#### **Comparative Table of Rho Kinase Inhibitors**

| Drug Name | Target/Enzyme | Target Tissue/System | Primary Clinical Indication |
| :--- | :--- | :--- | :--- |
| **Netarsudil** | Rho-kinase | Trabecular meshwork | Open-angle glaucoma |
| **Fasudil** | Rho-kinase | Vascular smooth muscle | Angina |
| **Belumosudil** | Rho-kinase | T-cells | Graft versus host disease |

> **Mnemonic for Netarsudil:**
> **NET**arsudil relaxes the trabecular **NET**work to let the fluid drain out.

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
