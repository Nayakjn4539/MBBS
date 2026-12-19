---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 537
---

# Airway Resistance

### Airway Resistance (Raw)

**Definition**: Airway resistance is the frictional resistance to the flow of air through the conducting airways. It is a primary determinant of the speed at which gas flows into and out of the lungs for a given pressure gradient. 

#### Distribution of Airway Resistance
* **Highest Resistance**: Contrary to what might be intuitively expected, the highest resistance occurs in the **medium-sized bronchi** (up to the first eight airway generations).
* **Lowest Resistance**: Occurs in the smallest distal airways (e.g., terminal bronchioles). Although individual small airways have a microscopic radius, they branch extensively. Their arrangement in parallel provides a **massive total cross-sectional area**, which drops the collective resistance to near zero.

> [!warning] Diagram Alert
> Graph plotting airway resistance against airway generation, showing a peak at the medium-sized bronchi and dropping to near zero in the respiratory zone

#### Factors Affecting Airway Resistance

**1. Lung Volume**
There is a strict **inverse relationship** between lung volume and airway resistance.
* **At high lung volumes**: As the lungs expand, the surrounding lung parenchyma pulls the airways open via **radial traction** (also known as interdependence). This expands the airway caliber and **markedly decreases resistance**.
* **At low lung volumes**: Radial traction is lost, airway caliber decreases, and **airway resistance increases**.

**2. Bronchial Smooth Muscle Tone (Neurohumoral Regulation)**
* **Parasympathetic Nervous System**: Efferent fibers from the vagus nerve release **acetylcholine**, which binds to muscarinic receptors on airway smooth muscle. This causes **bronchoconstriction** and an **increase in airway resistance**. This pathway is reflexively triggered by inhalation of irritants (smoke, dust, cold air).
* **Sympathetic Nervous System**: Postganglionic neurons release **norepinephrine** (and the adrenal medulla releases epinephrine), which activates **$\beta_2$-adrenergic receptors** on airway smooth muscle. This leads to **bronchodilation** and a **decrease in airway resistance**.
* **Chemical Mediators**: Substances released by mast cells and recruited inflammatory cells (e.g., [[histamine]], thromboxane A2, prostaglandin F2, and [[leukotrienes]] such as LTB4, LTC4, LTD4) act directly on the smooth muscle to cause powerful bronchoconstriction. 

**3. Viscosity and Density of Inspired Gas**
* **Increased gas density**: Deep-sea diving increases barometric pressure and gas density, which significantly increases airway resistance and the [[work of breathing]].
* **Decreased gas density**: A mixture of helium and oxygen (**Heliox**) has a very low density. It makes breathing easier and is often used therapeutically in severe asthma (status asthmaticus).

**4. Local Chemical Factors**
* **Alveolar $PCO_2$**: A decrease in $PCO_2$ (**hypocapnia**) within the conducting airways leads to local bronchoconstriction, which increases resistance.

**5. Dynamic Airway Compression**
* During a forced expiration, the intrapleural pressure becomes highly positive. 
* This positive pressure compresses the small airways that lack cartilaginous support. This causes an exponential increase in airway resistance and limits the maximum expiratory flow at a critical location known as the **equal pressure point**.

---

#### Applied Physiology

* **Obstructive Pulmonary Disease**: Diseases such as [[asthma]], [[chronic bronchitis]], [[emphysema]], and [[cystic fibrosis]] are characterized by significantly increased airway resistance. This can be due to airway inflammation, excessive mucus secretion, or smooth muscle spasm.
  * **Air Trapping**: In these patients, expiration becomes extremely difficult because the increased resistance shifts the equal pressure point toward the smaller airways, causing **premature airway closure** and trapping air inside the lungs.
* **Pharmacological Treatment**: 
  * **[[Bronchodilators]]**: Medications such as short-acting $\beta_2$-adrenergic agonists (e.g., albuterol) are used to relax airway smooth muscle, rapidly decreasing airway resistance during an asthma attack.
  * **Anticholinergics**: Block the parasympathetic muscarinic receptors to prevent bronchoconstriction.
* **Methacholine Challenge Test**: A clinical test used to diagnose hyperresponsive airways (classic in asthma). The patient inhales increasing concentrations of methacholine (a muscarinic agonist). A substantial drop in $FEV_1$ ($\ge$ 20%) at low doses confirms heightened airway resistance and reactivity.
* **Work of Breathing**: Increased airway resistance forces the respiratory muscles to expend extra energy to achieve adequate [[alveolar ventilation]]. To minimize this resistive work, patients with obstructive diseases naturally adapt by taking deeper, slower breaths (lower respiratory frequency).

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
