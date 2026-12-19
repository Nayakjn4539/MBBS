---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 406
---

# Myocardial Infarction)

### Pathogenesis of Myocardial Infarction

Myocardial Infarction (MI) is defined as the development of an area of myocardial necrosis resulting from a critical imbalance between myocardial oxygen supply and demand. In over 90% of cases, the underlying mechanism is an acute reduction in coronary blood flow secondary to coronary atherosclerosis complicated by superimposed coronary thrombosis.

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events from atherosclerotic plaque disruption to complete coronary arterial occlusion and subsequent myocardial necrosis

#### The Classic Sequence of Events: Coronary Atherothrombosis
The pathogenesis of a typical acute Myocardial Infarction unfolds in a rapid, cascading sequence of events within the coronary vasculature:

1. **Acute Plaque Change:** A pre-existing atherosclerotic plaque undergoes a sudden structural disruption. This can manifest as:
   * *Rupture or Fissuring:* Exposes highly thrombogenic subendothelial collagen and a necrotic core to the circulating blood.
   * *Erosion or Ulceration:* Strips away the protective endothelial cell layer.
   * *Intraplaque Hemorrhage:* Expansion of the plaque volume by bleeding into the atheroma, leading to acute luminal narrowing.
2. **Platelet Activation and Adhesion:** Circulating platelets immediately adhere to the exposed [[Platelets|von Willebrand factor]] and subendothelial collagen. They become activated, aggregate, and undergo a release reaction, secreting potent mediators like thromboxane A2, adenosine diphosphate (ADP), and [[serotonin]].
3. **Vasospasm:** The release of mediators from platelets (especially thromboxane A2 and serotonin), combined with impaired secretion of endothelium-derived relaxing factors (like [[nitric oxide]]), triggers intense localized vasospasm. This further compromises the vessel lumen.
4. **Activation of the Coagulation Cascade:** The exposed tissue factor in the plaque necrotic core triggers the extrinsic pathway of the coagulation cascade, generating [[Direct Thrombin Inhibitors|thrombin]] and ultimately converting [[fibrinogen]] into a stable fibrin meshwork.
5. **Coronary Occlusion:** The expanding platelet-fibrin thrombus rapidly evolves to completely or partially occlude the coronary artery lumen, abruptly halting distal blood flow and plunging the dependent myocardium into severe [[Acute Limb ischemia|ischemia]].

#### Cellular and Biochemical Evolution of Ischemic Injury
When coronary blood flow ceases, the affected cardiac myocytes undergo a predictable timeline of biochemical and structural alterations:

* **Seconds to Minutes:** Cessation of aerobic glycolysis leads to a rapid drop in [[adenosine triphosphate]] (ATP) and accumulation of [[Lactic Acid Formation|lactic acid]]. The cells lose their contractility within 1–2 minutes (*earliest functional consequence*).
* **< 30 Minutes:** The ischemic injury is *reversible*. The cells show cellular swelling, glycogen depletion, and mitochondrial changes, but can recover fully if myocardial reperfusion is established.
* **> 30 Minutes:** The injury crosses the threshold of irreversibility, culminating in coagulative necrosis. 
* **1 to 2 Hours:** Disruption of the [[sarcolemma]] (cell membrane) allows intracellular macromolecules, notably [[cardiac troponins]] (cTnT, cTnI) and creatine kinase-MB (CK-MB), to leak into the cardiac interstitium and systemic circulation, providing critical serum biomarkers for clinical diagnosis.

> [!warning] Diagram Alert
> Graph plotting the duration of myocardial ischemia against the progression from reversible cellular injury to irreversible coagulative necrosis

#### Pathogenesis Based on Infarct Morphology
The extent of myocardial necrosis depends heavily on the nature of the coronary occlusion and the presence of [[Pelvic Blood Vessels#Collateral Circulation|collateral circulation]].

| Feature | [[Ischemic Bowel disease#Transmural Infarction\|Transmural Infarction]] (STEMI) | Subendocardial Infarction (NSTEMI) |
| :--- | :--- | :--- |
| **Pathogenesis** | Complete, sustained occlusion of a major epicardial coronary artery by a massive thrombus overlying a ruptured plaque. | Partial/transient occlusion, or severe global [[Postural Hypotension\|hypotension]] in the setting of severe coronary stenosis. |
| **Extent of Necrosis** | Involves the full thickness of the ventricular wall in the territory of the occluded vessel. | Confined to the inner one-third to one-half of the ventricular wall (the zone least perfused and most vulnerable). |
| **ECG Findings** | Characterized by ST-segment elevation and the subsequent development of pathologic Q waves. | Usually shows ST-segment depression or T-wave inversion; no Q waves. |
| **Plaque Status** | Associated with acute plaque disruption and totally obstructive coronary thrombosis. | Plaque disruption may be present, but the thrombus is typically non-occlusive or rapidly lysed. |

#### Non-Atherosclerotic Causes of Myocardial Infarction
In approximately 10% of cases, Myocardial Infarction occurs without typical coronary atherothrombosis. 

**Mnemonic to remember Non-Atherosclerotic Causes:** **"SAVE"**
* **S**hock / Systemic Hypotension: Global drop in perfusion pressure affecting the most vulnerable subendocardial zone.
* **A**rteritis: Inflammatory diseases of blood vessels, such as [[Kawasaki disease]] (often affecting children), [[Polyarteritis nodosa]], or [[Takayasu arteritis]].
* **V**asospasm: Intense, unprovoked coronary spasm, famously associated with cocaine toxicity, ephedrine, or Prinzmetal angina.
* **E**mbolism: Lodging of a distant embolus into the coronary tree. Sources include a mural thrombus from the left atrium (in [[atrial fibrillation]]), valvular vegetations from [[infective endocarditis]], or paradoxical emboli.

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
