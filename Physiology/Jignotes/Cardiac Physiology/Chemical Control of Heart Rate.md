---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 187
---

# Chemical Control of Heart Rate

The heart rate is exquisitely sensitive to various chemical factors in the blood, primarily driven by circulating hormones and alterations in blood gases and pH. These chemical controls function through both direct actions on the myocardium and indirect reflex pathways mediated by the nervous system.

#### 1. Hormonal Control of Heart Rate
The endocrine system profoundly influences cardiac rhythmicity and contractility through the secretion of specific hormones into the systemic circulation. 

*   **[[Catecholamines]] ([[Epinephrine]] and [[Norepinephrine]]):** 
    *   Secreted directly into the blood by the [[adrenal medulla]] in response to sympathetic nervous system activation.
    *   Both epinephrine and norepinephrine exert a potent positive chronotropic effect (increased heart rate) and positive inotropic effect (increased contractility) on the heart.
    *   These effects are mediated primarily by binding to beta-1 adrenergic receptors ($\beta_1$-receptors) located on the sinoatrial node (SA node) and throughout the myocardium. 
    *   At the cellular level, this activation increases intracellular cyclic AMP ([[Adenylyl Cyclase-cAMP System|cAMP]]), which subsequently enhances [[calcium]] influx and accelerates the depolarization of pacemaker cells.
*   **[[Thyroid Hormones]] ([[Thyroxine]] / T4 and [[Triiodothyronine]] / T3):** 
    *   Optimal levels of thyroid hormones are critical for normal cardiac performance. 
    *   An excess of thyroid hormone (such as in [[thyrotoxicosis]] or [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]) significantly enhances [[cardiac output]] by increasing both heart rate and stroke volume. 
    *   Thyroxine upregulates the expression and sensitivity of cardiac $\beta$-adrenergic receptors, amplifying the heart's response to circulating catecholamines. 
    *   Conversely, a deficiency in these hormones (such as in [[myxedema]]) causes significant [[bradycardia]].
*   **[[Glucagon]]:** 
    *   Secreted by the alpha cells of the [[pancreas]], glucagon exerts strong positive chronotropic and inotropic effects on the heart. 
    *   It binds to specific glucagon receptors on the heart and increases intracellular cAMP, an action that is completely independent of $\beta$-adrenergic receptors.

#### 2. Control by Blood Gases and pH ($O_2$, $CO_2$, and $H^+$)
Changes in the arterial blood concentrations of oxygen, carbon dioxide, and hydrogen ions alter cardiac function directly at the tissue level and indirectly through the stimulation of [[chemoreceptors]].

*   **[[Hypoxia]] (Decreased Oxygen):**
    *   *Indirect Effect (Moderate Hypoxia):* A moderate drop in arterial $O_2$ tension reflexively increases the heart rate ([[tachycardia]]). This is mediated by the stimulation of [[peripheral chemoreceptors]] (such as the carotid bodies and aortic bodies), which trigger the release of catecholamines from the adrenal medulla and increase sympathetic outflow to the heart.
    *   *Direct Effect (Severe Hypoxia):* If hypoxia becomes severe or prolonged, the lack of oxygen directly depresses the myocardium, leading to bradycardia and a profound decrease in cardiac pumping ability.
*   **[[Hypercapnia]] (Increased Carbon Dioxide):**
    *   Elevated levels of $CO_2$ in the blood exert a direct depressant effect on the myocardium, thereby decreasing the heart rate.
*   **[[Acidosis]] (Increased $H^+$ / Decreased pH):**
    *   An increase in hydrogen ion concentration (acidosis) strongly depresses the myocardium and slows the heart rate. 
    *   The reduced intracellular pH diminishes the amount of calcium released from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] and decreases the overall sensitivity of the cardiac myofilaments to calcium, severely dampening cardiac excitation and contraction.

> [!warning] Diagram Alert
> Flowchart illustrating the dual pathways of hypoxia on heart rate: showing the indirect sympathetic tachycardia response vs. the direct myocardial depressant bradycardia response

#### Summary of Chemical Influences on Heart Rate

| Chemical Factor | Primary Receptor / Sensor | Net Effect on Heart Rate |
| :--- | :--- | :--- |
| **Epinephrine / Norepinephrine** | Beta-1 adrenergic receptors | Increased (Tachycardia) |
| **Thyroxine (T4)** | Intracellular thyroid hormone receptors | Increased (Tachycardia) |
| **Glucagon** | Glucagon receptors | Increased (Tachycardia) |
| **Moderate Hypoxia** | Peripheral chemoreceptors | Increased (Reflex Tachycardia) |
| **Severe Hypoxia** | Direct myocardial effect | Decreased (Bradycardia) |
| **Hypercapnia** | Direct myocardial effect | Decreased (Bradycardia) |
| **Acidosis (Low pH)** | Intracellular contractile proteins | Decreased (Bradycardia) |

> **Mnemonic to remember Chemical Regulators of Heart Rate:**
> *To remember what makes your heart beat faster, think:* **GET** your heart racing!
> **G** = **Glucagon**
> **E** = **Epinephrine**
> **T** = **Thyroxine**
> 
> *To remember what slows/depresses the heart directly, think:* it makes the heart **ACH**e!
> **A** = **Acidosis** (Low pH)
> **C** = **[[Carbon Dioxide Transport in Blood|Carbon dioxide]]** (Hypercapnia)
> **H** = **Hypoxia** (Severe)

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
