---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 656
---

# Isosorbide

### Isosorbide: Pharmacological Classification and Context

*Note: Within the provided sources, **isosorbide** is exclusively discussed in the form of its nitrate derivatives (isosorbide dinitrate and isosorbide mononitrate), which belong to the class of vasodilators and organic nitrates, not true diuretics. Any information regarding pure isosorbide as an oral [[osmotic diuretic]] (sometimes used in clinical practice for lowering intraocular pressure in [[glaucoma]]) is outside the provided source material and should be independently verified.* 

### Role of Isosorbide Dinitrate in Conjunction with Diuretics

While not a diuretic itself, isosorbide dinitrate is heavily utilized alongside diuretics in cardiovascular pharmacotherapy, particularly in the management of [[heart failure]] with reduced ejection fraction (HFrEF). 

*   **Complementary Hemodynamic Effects:** 
    *   Diuretics (such as [[furosemide]], torsemide, and [[bumetanide]]) are initiated to promote sodium excretion and water excretion, directly addressing fluid overload and [[congestion]]. 
    *   **Isosorbide dinitrate** acts as a direct venodilator. It releases [[nitric oxide]] (NO), which activates guanylyl cyclase to increase intracellular cGMP, leading to the relaxation of vascular smooth muscle. 
    *   Together, diuretics and isosorbide dinitrate profoundly decrease [[venous return]] and cardiac preload, effectively relieving symptoms of [[Hemodynamic Pulmonary Edema|pulmonary edema]] and [[Common Respiratory symptoms#Dyspnea|dyspnea]].
*   **Combination Therapy:** Isosorbide dinitrate is frequently combined with the arterial vasodilator hydralazine as a fixed-dose combination (FDC hydralazine/isosorbide dinitrate) to simultaneously reduce both preload and afterload in the failing heart, which has been shown to improve survival.

| Drug Class | Clinical Examples | Primary Mechanism | Hemodynamic Effect |
| :--- | :--- | :--- | :--- |
| **Diuretics** | Furosemide, Bumetanide, [[Metolazone]] | Inhibit sodium reabsorption in the [[nephron]] to promote diuresis, | Decreases total circulating [[Blood Volume Measurement\|blood volume]] and preload |
| **Vasodilators** | Isosorbide dinitrate, Isosorbide mononitrate | Direct relaxation of vascular smooth muscle via nitric oxide | Venous pooling decreases venous return and preload without a "steal effect" |

### [[Osmotic Diuretics]]: The Prototypical Agent

Because the specific context of the query surrounds diuretics, it is vital to understand how true osmotic diuretics function in the body. According to the sources, the prototypical drug in this class is **[[mannitol]]**. 

**Mechanism of Action**
*   Osmotic diuretics are freely filtered at the glomerulus but are not reabsorbed by the renal tubules.
*   They remain in the tubular lumen and exert an opposing osmotic force that actively prevents water reabsorption.
*   This disruption primarily occurs in the [[proximal convoluted tubule]] and the descending limb of the [[Loop of Henle]].
*   They cannot freely cross [[Cell Membrane|cell membranes]]; therefore, their presence in the extracellular space draws water out of cells, leading to extracellular volume expansion and an increase in renal blood flow.

**Therapeutic Indications for Osmotic Diuretics**
*   **Reduction of Intracranial Pressure:** Used widely via intravenous bolus to manage [[cerebral edema]] secondary to [[traumatic brain injury]] or [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Reduction of Intraocular Pressure:** Used before and after ocular surgery to prevent acute spikes in pressure.
*   **Protection of Renal Function:** Administered to maintain glomerular filtration rate and urine flow in impending [[acute renal failure]] due to [[shock]], severe trauma, or hemolytic reactions.

**Mnemonic for Mannitol Indications:** 
Remember the letters **ABCDE**:
1.  **A**cute congestive glaucoma
2.  **B**raking of diuretics
3.  **C**erebral edema
4.  **D**ialysis dysequilibrium
5.  **E**xpected (impending) renal failure

> [!warning] Diagram Alert
> Flowchart demonstrating the synergistic physiological pathways of loop diuretics (reducing fluid volume via the kidneys) and isosorbide dinitrate (increasing venous capacitance via nitric oxide release) to collectively lower cardiac preload in heart failure patients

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
