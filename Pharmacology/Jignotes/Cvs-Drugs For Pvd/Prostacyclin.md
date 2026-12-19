---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Drugs For Pvd
up: 626
---

# Prostacyclin

### **Prostacyclin (PGI2)**

**Overview**
Prostacyclin (also known as PGI2 or Prostaglandin I2) is a biologically active lipid mediator synthesized primarily by the vascular endothelium from prostaglandin endoperoxides. It plays a crucial role in vascular homeostasis by acting as a potent vasodilator and a powerful endogenous inhibitor of [[Platelets|platelet aggregation]]. 

**Synthesis and Physiology**
*   **Source:** Produced primarily in the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] of arterial walls.
*   **Enzyme:** Synthesized via the [[cyclooxygenase pathway]] (COX) followed by the action of prostacyclin synthase.
*   **Function:** Acts as a local physiological antagonist to thromboxane A2 (TxA2), maintaining blood fluidity and vascular patency.

---

### **Mechanism of Action**
Prostacyclin and its synthetic analogs exert their physiological effects by interacting with specific cell surface receptors:
1. **Receptor Activation:** Binds to the prostacyclin receptor (IP receptor), which is a [[G Proteins|G protein-coupled receptor]] (GPCR).
2. **Second Messenger System:** Activation of the IP receptor stimulates adenylyl cyclase, leading to an increase in intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels.
3. **Cellular Effects:**
    *   **In Vascular Smooth Muscle Cells:** Increased cAMP decreases intracellular calcium levels, leading to smooth muscle relaxation and profound vasodilation.
    *   **In Platelets:** Increased cAMP inhibits platelet activation, adhesion, and platelet aggregation.

---

### **Pharmacological Actions**
*   **Blood Vessels:** Causes potent vasodilation of both arterial and venous beds, leading to a reduction in peripheral vascular resistance and blood pressure.
*   **Platelets:** Exerts strong antiplatelet effects, preventing thrombus formation and potentially dispersing existing platelet aggregates.
*   **Gastrointestinal Tract:** [[Prostaglandins]] like PGE2 and PGI2 are cytoprotective; they stimulate the secretion of mucus and bicarbonate, bring about local vasodilation, and inhibit gastric acid secretion.

---

### **Prostacyclin Analogs**
Because natural endogenous prostacyclin has a very short half-life (a few minutes), stable synthetic analogs have been developed for clinical use.

| **Drug Name** | **Route of Administration** | **Key Clinical Features** |
| :--- | :--- | :--- |
| **Epoprostenol** | Intravenous (continuous infusion) | Identical to naturally occurring PGI2. Extremely short half-life; requires a central venous catheter and continuous infusion pump. |
| **Iloprost** | Inhalational, Intravenous | Longer half-life than epoprostenol. The inhaled form is specifically targeted for the pulmonary vasculature. |
| **Treprostinil** | Subcutaneous, Intravenous, Inhalational, Oral | Longer duration of action. The subcutaneous route allows for continuous delivery without a central line. |
| **Selexipag** | Oral | A non-prostanoid selective prostacyclin receptor agonist used similarly to prostacyclin analogs. |

---

### **Therapeutic Uses**

#### 1. Peripheral Vascular Disease (PVD)
While vasoactive drugs are broadly indicated for conditions like peripheral vascular disease and Raynaud's disease, prostacyclin analogs are specifically utilized in severe peripheral vascular conditions:
*   **Critical Limb Ischemia (CLI):** Used to relieve rest pain and promote the healing of ischemic ulcers when surgical revascularization is not feasible. 
*   **[[Thromboangiitis Obliterans|Buerger's Disease]] (Thromboangiitis Obliterans):** Intravenous iloprost is often considered a treatment of choice to improve symptoms and halt necrosis in patients with severe ischemia.
*   **[[Raynaud's Phenomenon]]:** Intravenous infusions of prostacyclin analogs can be used for severe, refractory cases of Raynaud's phenomenon, particularly those secondary to scleroderma with impending digital ulceration or gangrene. 

#### 2. Pulmonary Arterial Hypertension (PAH)
*   **Primary Indication:** Prostacyclin analogs are a cornerstone in the management of [[pulmonary arterial hypertension]].
*   **Benefits:** They significantly reduce pulmonary vascular resistance, improve exercise capacity, delay clinical worsening, and enhance survival.

#### 3. Other Uses
*   **Extracorporeal Circulation:** Occasionally used to prevent platelet consumption during hemodialysis or [[cardiopulmonary bypass]] when [[heparin]] is contraindicated.

---

### **Adverse Effects**
The adverse effects of prostacyclin therapy are primarily extensions of its potent vasodilatory and pharmacological properties:
*   **Cardiovascular:** Flushing, hypotension, reflex tachycardia.
*   **Neurological:** Headache (very common, nitrate-like).
*   **Gastrointestinal:** Nausea, vomiting, diarrhea.
*   **Musculoskeletal:** Jaw pain (classically seen with epoprostenol and treprostinil), myalgia.
*   **Local Reactions:** Infusion site pain and erythema (especially common with subcutaneous treprostinil).

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Prostacyclin on vascular smooth muscle and platelets via the cAMP pathway

*Note: Some specific clinical indications and details regarding the use of prostacyclin analogs for Peripheral Vascular Disease (such as Buerger's disease and Critical Limb Ischemia) are drawn from general medical knowledge, as the provided sources establish the foundation of PGI2 but offer limited explicit detail on these specific PVD treatment protocols. You may want to independently verify this specific clinical application.*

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
