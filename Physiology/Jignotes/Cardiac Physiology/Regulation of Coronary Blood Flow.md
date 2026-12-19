---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 214
---

# Regulation of Coronary Blood Flow

The regulation of coronary blood flow ensures that the myocardium receives an adequate supply of oxygen and nutrients to meet its continuous metabolic demands. It is governed by a combination of physical, metabolic, neural, and autoregulatory mechanisms.

#### 1. Mechanical / Physical Factors (Extravascular Compression)
The physical compression of blood vessels by the contracting heart muscle significantly impacts the timing and volume of [[coronary circulation]].
*   **Systole:** During ventricular systole, left coronary arterial blood flow is heavily restricted due to the forceful extravascular compression of the intramyocardial blood vessels within the thick walls of the left ventricle. 
*   **Diastole:** Blood flow is greatest during diastole, when the [[cardiac muscle]] relaxes, removing the compressive forces on the vessels.

> [!warning] Diagram Alert
> Graph plotting phasic coronary blood flow against aortic pressure, left ventricular pressure, and the ECG, demonstrating the sharp drop in flow during systole and the peak flow during early diastole.

#### 2. Metabolic Regulation (The Primary Controller)
Metabolic regulation is the most critical controller of coronary blood flow, closely matching blood delivery to myocardial oxygen consumption. When metabolic activity increases, local coronary resistance vessels dilate to supply more oxygen.
*   **[[Hypoxia]]:** A drop in oxygen tension is a powerful direct vasodilator in coronary vessels.
*   **Berne's Hypothesis:** When the metabolic rate is elevated or during hypoxia (inadequate O2 supply), cellular [[Adenosine Triphosphate|ATP]] breaks down into [[Adenosine Diphosphate\|ADP]] and ultimately forms [[adenosine]]. Adenosine diffuses out of the cardiomyocytes, acts on the vessel wall, and causes profound coronary vasodilation.
*   **Other Vasodilator Metabolites:** Increased cardiac work leads to the accumulation of various local vasodilators, including:
    *   [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (CO2)
    *   Hydrogen ions (H+)
    *   Potassium ions (K+) and ATP-sensitive potassium channels
    *   [[Prostaglandins]] (PG)
    *   Lactate
    *   Substance P
    *   [[Nitric oxide]] (NO)

> **Mnemonic for Coronary Vasodilators:** 
> **HACK P**roblems!
> **H**ypoxia / **H**+
> **A**denosine (Most important)
> **C**O2
> **K**+ (Potassium)
> **P**rostaglandins

#### 3. Neural and Neurohumoral Regulation
The [[autonomic nervous system]] exerts both direct and indirect effects on the coronary vasculature. However, the indirect metabolic effects almost always override the direct neural effects.

##### A. Sympathetic Nervous System
*   **Direct Effects:** The coronary arteries contain both alpha-adrenergic receptors and beta-adrenergic receptors.
    *   **Alpha (α) receptors:** Predominantly found in epicardial coronary vessels; stimulation causes vasoconstriction.
    *   **Beta (β) receptors:** Predominantly found in intramuscular arteries; stimulation causes vasodilation. Overall, β receptors outnumber α receptors in the coronary arteries.
*   **Indirect Effects (Dominant):** Sympathetic stimulation markedly increases heart rate and myocardial contractility. This stronger contraction and [[tachycardia]] initially tend to restrict flow via compression, but they rapidly increase myocardial metabolic activity and oxygen consumption. The resulting surge in vasodilator metabolites easily overrides the direct sympathetic vasoconstriction, leading to a net increase in coronary blood flow.

##### B. Parasympathetic Nervous System (Vagal Control)
*   **Direct Effects:** The vagus nerve sparsely innervates the ventricular coronary system. The release of [[acetylcholine]] causes mild direct vasodilation of the coronary arteries.
*   **Indirect Effects (Dominant):** Parasympathetic stimulation slows the heart rate and slightly depresses contractility. This decreases cardiac oxygen consumption, leading to a reduction in local metabolite release and an indirect coronary vasoconstriction.

#### 4. Autoregulation of Coronary Blood Flow
The heart demonstrates robust autoregulation, which is the intrinsic ability of an organ to maintain a constant blood flow despite changes in perfusion pressure. The coronary blood flow is strictly regulated and remains relatively constant when the mean arterial pressure (MAP) is maintained between 60 and 150 mmHg. 

### Summary of Coronary Blood Flow Control

| Mechanism | Primary Mediators / Location | Physiological Effect |
| :--- | :--- | :--- |
| **Mechanical** | Extravascular compression by myocardium | ↓ Flow during systole; ↑ Flow during diastole |
| **Metabolic** | Adenosine, Hypoxia, Nitric Oxide, K+, H+ | Profound vasodilation matching O2 demand |
| **Direct Sympathetic** | Epicardial vessels (α-receptors) <br> Intramuscular arteries (β-receptors) | Vasoconstriction <br> Vasodilation |
| **Indirect Sympathetic** | Increased Heart Rate & Contractility | Massive vasodilation (overrides direct effects) |
| **Direct Parasympathetic** | Acetylcholine | Mild vasodilation |
| **Indirect Parasympathetic**| Decreased Heart Rate | Indirect vasoconstriction due to lower O2 demand |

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
