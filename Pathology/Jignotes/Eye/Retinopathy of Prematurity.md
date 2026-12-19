---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1089
---

# Retinopathy of Prematurity

*Note: The detailed clinical and pathological information regarding this condition is drawn from external medical knowledge to provide a comprehensive answer and requires independent verification, as the provided documents do not contain specific details on this topic.*

### Retinopathy of Prematurity (ROP)

**Definition**
Retinopathy of Prematurity (historically known as Retrolental fibroplasia) is a vasoproliferative eye disorder that primarily affects premature neonates. It is characterized by the abnormal development and growth of retinal blood vessels, which can lead to fibrovascular scarring, traction, and eventually [[retinal detachment]].

**Aetiology and Risk Factors**
*   **Prematurity:** Gestational age < 32 weeks is the most significant risk factor. The more premature the infant, the greater the risk.
*   **Low Birth Weight (LBW):** Birth weight < 1500 grams.
*   **Supplemental oxygen therapy:** Exposure to high ambient oxygen levels disrupts normal [[angiogenesis]]. 
*   **Other Neonatal Comorbidities:** [[Respiratory distress syndrome]], [[neonatal sepsis]], intraventricular hemorrhage, and poor postnatal weight gain.

> [!warning] Diagram Alert
> flowchart showing the biphasic pathogenesis of retinopathy of prematurity from hyperoxia to hypoxia and neovascularization

**Pathogenesis: The Biphasic Model**
Normal vascularization of the [[retina]] begins at the [[optic disc]] at 16 weeks of gestation and proceeds peripherally (reaching the nasal periphery by 36 weeks and the temporal periphery by 40 weeks). Premature birth interrupts this process, leading to a two-phase pathogenic mechanism:

1.  **Phase I: Vaso-obliteration (Hyperoxic Phase)**
    *   Occurs from birth to roughly postmenstrual week 30.
    *   The premature infant is exposed to an extrauterine environment (or supplemental oxygen therapy) which is relatively hyperoxic compared to the hypoxic intrauterine environment.
    *   Hyperoxia leads to the downregulation of Vascular endothelial growth factor (VEGF) and Insulin-like growth factor 1 ([[Insulin-like Growth Factors|IGF-1]]).
    *   *Result:* Cessation of normal retinal vascular development and obliteration/loss of existing immature capillary networks.
2.  **Phase II: Vasoproliferation (Hypoxic Phase)**
    *   Occurs from postmenstrual week 31 to 34.
    *   As the avascular, maturing retina continues to develop, its metabolic demand increases, leading to severe localized tissue hypoxia.
    *   Hypoxia triggers a massive pathological upregulation of VEGF and other angiogenic factors.
    *   *Result:* Pathological neovascularization (abnormal, fragile blood vessels) at the junction of the vascular and avascular retina. These vessels grow into the vitreous body, bleed easily, and induce fibrovascular proliferation.

**International Classification of ROP (ICROP) Stages**
The severity of Retinopathy of Prematurity is graded into distinct morphologic stages based on ophthalmoscopic findings:

| Stage | Morphological Features | Pathological Description |
| :--- | :--- | :--- |
| **Stage 1** | Demarcation line | A thin, flat, white line separating the vascularized posterior retina from the avascular anterior retina. |
| **Stage 2** | Ridge | The demarcation line grows in volume, becoming a raised, pinkish-white ridge. |
| **Stage 3** | Extraretinal fibrovascular proliferation | Abnormal neovascularization extends from the ridge into the vitreous cavity. |
| **Stage 4** | Partial Retinal detachment | **4A:** Extrafoveal (spares the [[macula]]). <br> **4B:** Foveal (involves the macula). Tractional forces from fibrous scar tissue detach the retina. |
| **Stage 5** | Total Retinal detachment | Complete detachment of the retina, often resulting in a funnel-shaped configuration. |

**Plus Disease**
*   Defined as significant venous dilatation and arterial tortuosity of the posterior retinal vessels.
*   Indicates severe, highly active vascular disease and a high risk of rapid progression.
*   When present, a "+" is added to the clinical stage (e.g., Stage 3+).

**Clinical Features and Sequelae**
*   *Early stages:* Asymptomatic; requires routine fundoscopic screening by an ophthalmologist in high-risk premature neonates.
*   *Late stages/Sequelae:*
    *   [[Leukocoria]] (white pupillary reflex) due to dense retrolental fibrous tissue.
    *   [[Strabismus]] and [[Nystagmus]].
    *   Severe myopia (nearsightedness).
    *   [[Cataract]] and secondary [[glaucoma]].
    *   Complete [[blindness]] (in untreated Stage 5 disease).

**Mnemonic for ROP Risk Factors and Pathogenesis**
**"OXYGEN"**
*   **O** - Oxygen toxicity (Phase I hyperoxia downregulates VEGF)
*   **X** - X-tremely low birth weight (< 1500g)
*   **Y** - Young gestational age (< 32 weeks)
*   **G** - Growth factors altered (decreased IGF-1 initially, then massively increased VEGF)
*   **E** - Eye examination crucial (Routine fundoscopy screening needed)
*   **N** - Neovascularization (Phase II hypoxia creates fragile vessels)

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
