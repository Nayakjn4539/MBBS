---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 210
---

# Coronary Circulation

### Functional Anatomy of Coronary Circulation

The myocardium receives its nutritive blood supply almost entirely through the coronary circulation. The major vessels are situated on the epicardial surface and penetrate inward to perfuse the inner layers of the heart.

*   **Arterial Supply:** The right coronary artery and left coronary artery arise from the root of the aorta behind the cusps of the aortic valve. 
    *   The left coronary artery primarily supplies the left ventricle and left atrium, rapidly dividing into the anterior descending branch and the circumflex branch.
    *   The right coronary artery primarily supplies the right ventricle and right atrium.
*   **Venous Drainage:** The majority of the deoxygenated blood from the left ventricle returns to the right atrium via the coronary sinus, while blood from the right ventricle returns via the anterior cardiac veins. 
*   **Direct Chamber Communications:** A small amount of blood empties directly into the cardiac chambers via arteriosinusoidal vessels (connecting arterioles to chambers), arterioluminal vessels (small arteries opening directly into atria and ventricles), and thebesian vessels (small veins connecting capillary beds to the chambers).

> [!warning] Diagram Alert
> flowchart showing the branching of the left and right coronary arteries and their respective venous drainage pathways

### Physiological Properties of Coronary Circulation

#### 1. Phasic Coronary Blood Flow
Blood flow through the coronary vessels is highly phasic and depends largely on the mechanical compression exerted by the contracting myocardium.
*   **During Systole:** The contraction of the left ventricle drastically compresses the intramuscular blood vessels, significantly restricting coronary blood flow. 
*   **During Diastole:** As the cardiac muscle relaxes, the extravascular compression is removed, and blood flow through the left coronary artery peaks.
*   *Note:* The flow in the right coronary artery undergoes much less phasic variation because the compressive forces in the much thinner right ventricle are significantly lower than those in the left.

#### 2. Perfusion Pressure Generation
Unlike most systemic capillary beds where mean arterial pressure drives flow, the heart generates its own primary driving force for perfusion. 
*   **Formula:** Coronary perfusion pressure = Aortic diastolic pressure - Left ventricular end-diastolic pressure. 
*   Because flow peaks during diastole, conditions that reduce aortic diastolic pressure or increase Left ventricular end-diastolic pressure can critically impair myocardial perfusion and lead to myocardial ischemia.

#### 3. Collateral Circulation
The heart features very poor native [[Pelvic Blood Vessels#Collateral Circulation|collateral circulation]] under normal physiological conditions.
*   The coronary arteries are functionally considered end arteries. 
*   An abrupt occlusion of a large coronary vessel (e.g., by a thrombus) typically leads to severe myocardial ischemia and subsequent [[Myocardial Infarction)|myocardial infarction]] because preexisting anastomoses are too small to provide sufficient alternative blood flow.

#### 4. Aerobic Metabolism and Oxygen Utilization
The heart is highly dependent on [[aerobic metabolism]] and possesses numerous [[mitochondria]] (comprising up to 30% of the cell volume) to facilitate [[Oxidative Phosphorylation|oxidative phosphorylation]].
*   **Oxygen Extraction:** The resting heart extracts a near-maximal amount of oxygen from the blood; thus, cardiac venous oxygen tension is very low. 
*   Because extra extraction is largely impossible, any increase in myocardial oxygen demand (e.g., during exercise) must be met by a proportional increase in coronary blood flow. 

#### 5. Source of Energy
To sustain its immense, continuous workload, the heart readily utilizes multiple substrates for ATP synthesis. Under basal conditions, the energy requirements are met by:
*   **[[Fatty acids]]:** 60% to 70%.
*   **[[Carbohydrates]] (Glucose):** ~35%.
*   **[[Ketone bodies]] and [[amino acids]]:** ~5%.
*   Under conditions of [[hypoxia]] or [[Acute Limb ischemia|ischemia]], the heart attempts to rely on [[anaerobic glycolysis]], but this process consumes vast amounts of glucose while generating inadequate energy and causing an accumulation of [[Lactic Acid Formation|lactic acid]].

#### 6. Capillary Density
The myocardium features an incredibly rich capillary network to support its high metabolic demands. 
*   The capillary density per square millimeter is extremely high, essentially providing one capillary for every single cardiac muscle fiber. This reduces the diffusion distance for oxygen and nutrients, ensuring rapid equilibration between blood and myocytes.

#### 7. Autoregulation
The coronary circulation exhibits excellent autoregulation, maintaining a relatively constant blood flow despite fluctuations in mean arterial pressure (MAP) between 60 and 150 mmHg. 
*   If MAP falls or rises within this range, local vascular resistance appropriately adjusts to keep blood flow strictly coupled to the metabolic demands of the heart. 
*   Metabolic control mechanisms easily override direct neural ([[Autonomic Nervous System|sympathetic nervous system]]) influences on the coronary vasculature.

#### 8. Hypoxia and Metabolic Vasodilation
The tight coupling between cardiac work and coronary blood flow is mediated by local metabolic vasodilator factors. Hypoxia (inadequate oxygen supply relative to demand) is the most powerful trigger for coronary vasodilation.

**Berne's hypothesis:** 
When the metabolic rate of the heart increases or during hypoxia, cellular ATP is rapidly degraded to AMP. The AMP is further degraded into [[adenosine]], which leaks out of the cardiomyocytes into the interstitial space. Adenosine acts as an extremely potent vasodilator on the coronary vessels to rapidly increase blood flow, after which it is either reabsorbed or degraded.

Other key metabolic factors that contribute to local coronary vasodilation include:
*   Potassium ions ($K^+$)
*   Hydrogen ions ($H^+$)
*   [[Carbon Dioxide Transport in Blood|Carbon dioxide]] ($CO_2$)
*   [[Prostaglandins]]
*   [[Nitric oxide]] (NO)
*   Lactate.

> **Mnemonic for Coronary Vasodilators:** 
> **CHALK PN** 
> **C** = $CO_2$
> **H** = $H^+$ (Hydrogen ions) / Hypoxia
> **A** = Adenosine
> **L** = Lactate
> **K** = $K^+$ (Potassium)
> **P** = Prostaglandins
> **N** = Nitric oxide

> [!warning] Diagram Alert
> flowchart showing the breakdown of ATP to adenosine during hypoxia and its effect on coronary vasodilation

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
