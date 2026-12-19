---
status: pending
tags: []
subject: Physiology
topic: Deep Sea Physiology
up: 583
---

# Decompression Sickness

Decompression sickness (also known as Dysbarism or [[Decompression Sickness|Caisson disease]]) is a pathophysiological condition that occurs when subjects exposed to high atmospheric pressures are suddenly brought to low atmospheric pressures. This is predominantly seen in deep-sea divers, workers in caisson chambers, or individuals rapidly ascending to high altitudes in unpressurized aircraft cabins. 

### Pathophysiology
The underlying mechanism involves the solubility of gases in body tissues under extreme pressure:
*   During a deep sea dive, the pressure increases by 1 atmosphere for every 10 meters of depth.
*   Divers typically breathe gas mixtures containing large amounts of nitrogen gas. 
*   At high pressures beneath the sea, nitrogen dissolves extensively into the [[blood]] and body tissues (especially adipose tissue due to high lipid solubility). 
*   As long as the diver remains at depth, the high external pressure keeps the excess nitrogen gas dissolved. 
*   If the ascent to the surface (1 atm) is too rapid, the total gas pressure inside the body fluids dramatically exceeds the external pressure.
*   This pressure differential forces the dissolved nitrogen to rapidly escape the dissolved state, forming nitrogen bubbles in the [[blood vessels]] and tissues.
*   These bubbles act as gas emboli, physically plugging small blood vessels and causing [[Acute Limb ischemia|ischemia]].

> [!warning] Diagram Alert
> flowchart showing deep sea descent causing nitrogen dissolution followed by rapid ascent causing nitrogen bubble formation in blood vessels

### Clinical Features
Symptoms typically manifest within half an hour of reaching the surface, though in some cases gases remain in a supersaturated state and bubble formation is delayed for hours. The severity depends heavily on the percentage decrease in pressure; rapid reductions up to 50% are relatively safe, but drops below 45% of the original pressure trigger severe morbidity.

*   **Musculoskeletal:** Formation of bubbles in the joints and skeletal muscles causes severe, cramping pain commonly referred to as the bends.
*   **Respiratory:** Bubbles obstructing the pulmonary vessels cause [[Common Respiratory symptoms#Dyspnea|dyspnea]] and a feeling of respiratory compression, a condition clinically termed the chokes.
*   **Neurological:** Emboli blocking blood flow to the brain and spinal cord result in paresthesia, motor weakness, [[paralysis]], and potentially respiratory failure.
*   **Cardiovascular:** Bubbles within the coronary vessels obstruct blood flow, producing myocardial ischemia.

**Mnemonic to remember the presentation of Decompression Sickness:**
**BENDS**
**B** - Brain deficits and spinal cord damage
**E** - Emboli (nitrogen bubbles blocking vessels)
**N** - Nasty joint pain (the bends)
**D** - Dyspnea (the chokes)
**S** - Sudden ascent (the primary trigger)

### Prevention
The condition is effectively prevented by strict adherence to diving protocols and altered gas mixtures:
1.  **Gradual Ascent:** Divers must undergo slow recompression (gradual ascent to sea level) so the reduction in pressure never exceeds 50% at any given step.
2.  **Helium-Oxygen Mixtures:** In very deep dives, helium is substituted for nitrogen to vastly reduce the risk of decompression sickness and gas narcosis. 

| Property | Benefit of Helium over Nitrogen in Deep Dives |
| :--- | :--- |
| **Narcotic Effect** | Helium exerts only about one-fifth the narcotic effect of nitrogen. |
| **Tissue Solubility** | Only half the volume of helium dissolves in body tissues compared to nitrogen. |
| **Diffusion Rate** | Helium diffuses out of the tissues several times faster than nitrogen during decompression, clearing the body before bubbles can form. |
| **Gas Density** | Helium has one-seventh the density of nitrogen, which vastly decreases [[airway resistance]] and the [[work of breathing]] under extreme pressure. |

### Treatment
Immediate and aggressive intervention is necessary to prevent permanent ischemic tissue death or residual neural deficits.
1.  **Recompression Therapy:** As soon as symptoms appear, the patient must be placed in a pressurized cabin for immediate recompression to force the bubbles back into solution. 
2.  **Slow Decompression:** Quick recompression is then followed by carefully controlled, slow decompression.
3.  **Hyperbaric Oxygen Therapy:** Administration of 100% oxygen in a hyperbaric chamber is highly effective and widely used in treating decompression sickness and accelerating the washout of inert gases.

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
