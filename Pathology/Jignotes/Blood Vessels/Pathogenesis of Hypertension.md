---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 356
---

# Pathogenesis of Hypertension

### Normal Blood Pressure Regulation

The pathogenesis of [[Systemic hypertension|hypertension]] must be understood in the context of normal blood pressure homeostasis. Normal [[blood pressure]] is regulated by two major hemodynamic forces: [[cardiac output]] and `peripheral vascular resistance. The integration of various neural, humoral, and local inputs ensures adequate `systemic perfusion.

**Determinants of Blood Pressure:**

- **`Cardiac output`:** Determined by [[Blood Volume Measurement|blood volume]] (which is heavily dependent on [[sodium]], [[mineralocorticoids]], and [[atrial natriuretic peptide]]) and cardiac factors (such as `heart rate and `myocardial contractility).
- **`Peripheral vascular resistance`:** Regulated at the level of the arterioles by neural and humoral inputs.

**Humoral and Neural Factors Influencing Vascular Resistance:**

| Category            | Constrictors                                                                                     | Dilators                                         |
| :------------------ | :----------------------------------------------------------------------------------------------- | :----------------------------------------------- |
| **Neural Factors**  | `Alpha-adrenergic receptors                                                                      | `Beta-adrenergic receptors                       |
| **Humoral Factors** | [[Angiotensin\|Angiotensin II]], [[Catecholamines]], `Thromboxane, [[Leukotrienes]], `Endothelin | [[Prostaglandins]], [[Kinins]], [[Nitric oxide]] |
| **Local Factors**   | Autoregulation                                                                                   | [[Hypoxia]], low pH                              |

_[Source for table data: 646, 1189]_

> [!warning] Diagram Alert
> flowchart showing the integration of cardiac output and peripheral resistance in blood pressure regulation

---

### Classification and Pathogenesis of Hypertension

#### 1. Essential (Primary) Hypertension

Essential hypertension is idiopathic and accounts for approximately 90% of all hypertension cases. It is a multifactorial disorder resulting from the cumulative effects of multiple [[Cytochrome P450#Genetic Polymorphisms|genetic polymorphisms]] and interacting environmental factors.

The exact mechanisms remain partially obscure, but key pathogenic pathways include:

- **Genetic Factors:** Variations in genes regulating the [[renin-angiotensin-aldosterone system]] (RAAS) and renal sodium handling play a crucial role.
- **Renal Sodium Retention:** A fundamental defect in renal `sodium excretion leads to an increase in `intravascular volume. The expanded `blood volume` increases `cardiac output`, which leads to an elevation in blood pressure.
- **Vascular Changes:** Increased peripheral resistance may arise from structural changes in the vessel walls (vascular hypertrophy) or increased smooth muscle sensitivity to circulating `vasoconstrictors.
- **Environmental Factors:** Lifestyle factors such as `obesity, smoking, psychological stress, and high dietary salt intake strongly modify genetic susceptibility and potentiate disease progression.

#### 2. Secondary Hypertension

Secondary hypertension accounts for less than 10% of cases and results from a specific, identifiable underlying disease or anatomic defect.

**Common Mechanisms and Causes:**

- **Renal Disease:** [[Renal Artery Stenosis]] causes decreased renal perfusion, triggering the compensatory activation of the `renin-angiotensin-aldosterone system`.
- **Endocrine Disorders:** Primary aldosteronism promotes excessive sodium retention; [[Cushing syndrome]] causes hypervolemia and vascular reactivity; [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] releases massive amounts of `catecholamines` leading to severe episodic hypertension.
- **Neurologic/Other:** [[Sleep apnea]], acute stress, and increased `intracranial pressure can drive massive sympathetic output.

> **Mnemonic:** To remember the key causes of Secondary Hypertension, use **CHAPS**:
> **C**ushing syndrome
> **H**yperaldosteronism
> **A**ortic coarctation
> **P**heochromocytoma
> **S**tenosis of the renal arteries

---

### Vascular Pathology in Hypertension (Arteriolosclerosis)

Persistently elevated blood pressure induces structural alterations in the blood vessels, particularly small arteries and arterioles, an effect termed `arteriolosclerosis. This takes two distinct morphological forms depending on the chronicity and severity of the disease.

#### 1. Hyaline Arteriolosclerosis

- **Clinical Association:** Typically seen in chronic, benign hypertension and [[diabetes mellitus]].
- **Pathogenesis:** Chronic hemodynamic stress increases vascular permeability, allowing plasma components to leak across the `vascular endothelium. This leads to the subendothelial deposition of [[immunoglobulins]], [[Complement System|complement]], [[Coagulation Cascade)|fibrin]], and [[lipids]].
- **Morphology:** The vessel wall is thickened by a structureless, homogenous, pink `hyaline material, leading to marked luminal narrowing.

#### 2. Hyperplastic Arteriolosclerosis

- **Clinical Association:** Characteristically associated with malignant hypertension (a sudden, severe elevation of blood pressure, usually >200/120 mm Hg).
- **Pathogenesis:** The sudden, extreme elevation of pressure causes direct physical injury to the vessel wall, leading to `endothelial damage and massive `fibrin deposition.
- **Morphology:** Exhibits a classic "onion-skin" appearance due to concentric, laminated thickening of the vessel wall. This thickening consists of proliferating `smooth muscle cells, [[Alveolar-Capillary Membrane|collagen]], and duplicated `basement membranes. It is frequently accompanied by `fibrinoid necrosis of the vessel wall, an inflammatory change termed `necrotizing arteriolitis.

> [!warning] Diagram Alert
> illustration comparing the microscopic appearance of hyaline arteriolosclerosis and hyperplastic onion-skin arteriolosclerosis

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
