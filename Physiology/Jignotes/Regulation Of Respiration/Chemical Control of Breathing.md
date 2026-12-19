---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 567
---

# Chemical Control of Breathing

The ultimate goal of respiration is to maintain optimal concentrations of oxygen ($O_2$), carbon dioxide ($CO_2$), and [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$) in the tissues. The chemical control of respiration ensures that [[alveolar ventilation]] is precisely adjusted to maintain these blood gas levels and acid-base balance. 

This regulatory mechanism relies on specialized sensory receptors called [[chemoreceptors]], which continuously monitor the chemical composition of the arterial blood and [[cerebrospinal fluid]]. 

> [!warning] Diagram Alert
> Overall feedback loop of the chemical regulation of respiration showing central and peripheral chemoreceptors signaling the medullary respiratory center

The chemical control system is broadly divided into two major components based on the location of the receptors:
1. **[[Central chemoreceptors]]**
2. **[[Peripheral chemoreceptors]]**

---

#### 1. Central Chemoreceptors
The central chemoreceptors are responsible for detecting changes in the $pH$ of the cerebrospinal fluid (CSF) and brain interstitial fluid. They provide the primary tonic drive for ventilation under normal resting conditions.

*   **Location:** Found bilaterally just beneath the ventrolateral surface of the medulla oblongata (in close proximity to the medullary respiratory center).
*   **Primary Stimulus:** Highly sensitive to increased hydrogen ion ($H^+$) concentration in the CSF.
*   **Mechanism of Action:**
    1.  Circulating $H^+$ in the arterial blood cannot easily cross the Blood-Brain Barrier. Thus, systemic blood $pH$ changes have minimal direct effect on central receptors.
    2.  Conversely, $CO_2$ is highly lipid-soluble and freely diffuses across the blood-brain barrier from the blood into the cerebrospinal fluid.
    3.  Once inside the CSF, $CO_2$ reacts with water to form carbonic acid ($H_2CO_3$), a reaction catalyzed by the enzyme carbonic anhydrase.
    4.  Carbonic acid rapidly dissociates into bicarbonate ions ($HCO_3^-$) and hydrogen ions ($H^+$).
    5.  The newly generated $H^+$ strongly stimulates the central chemoreceptors, which transmit signals to the inspiratory center to increase the rate and depth of breathing (hyperventilation).
    6.  *Paradox:* A rise in blood $PCO_2$ ([[hypercapnia]]) ultimately delivers more $H^+$ to the medullary chemosensitive area than a direct rise in blood $H^+$. 

> [!warning] Diagram Alert
> Mechanism of CO2 crossing the blood-brain barrier, converting to H+ and HCO3-, and stimulating the central chemosensitive area of the medulla

---

#### 2. Peripheral Chemoreceptors
The peripheral chemoreceptors monitor the chemical composition of the systemic arterial blood. They are crucial for responding to low oxygen levels and rapid changes in blood chemistry.

*   **Location & Innervation:**
    *   **Carotid bodies:** Located at the bifurcation of the common carotid arteries. Afferent signals travel via the carotid sinus nerve (Hering's nerve) to the [[glossopharyngeal nerve]] (CN IX) and then to the nucleus tractus solitarius in the medulla.
    *   **Aortic bodies:** Located scattered along the aortic arch. Afferent signals travel via the vagus nerve (CN X) to the medulla.
*   **Cellular Structure:** The functional sensory cells are the **Type I glomus cells** (or type I cells), which are highly vascularized and contain synaptic vesicles filled with neurotransmitters (like [[Dopamine Precursor - Levodopa|dopamine]], [[acetylcholine]], and [[norepinephrine]]). They are surrounded by supporting **Type II sustentacular cells**.
*   **Primary Stimuli:** 
    *   **Decreased $PO_2$ ([[hypoxia]]):** These are the *only* receptors in the body that respond to low oxygen levels in the blood.
    *   **Increased $PCO_2$ (hypercapnia)**
    *   **Increased $H^+$ ([[acidosis]])**

> **Mnemonic:** 
> To remember the innervation of peripheral chemoreceptors:
> **"Carotid is Nine, Aortic is Ten"**
> *   **C**arotid body $\rightarrow$ **C**N **IX** (Glossopharyngeal)
> *   **A**ortic body $\rightarrow$ CN **X** (Vagus)

---

### Specific Responses to Blood Gases and pH

#### A. Response to Carbon Dioxide ($PCO_2$)
*   $CO_2$ is the most potent and important regulator of normal everyday ventilation. 
*   An increase in $PaCO_2$ (hypercapnia) triggers a linear increase in both the rate and depth of respiration to "blow off" the excess $CO_2$.
*   Approximately **70-80%** of the ventilatory response to $CO_2$ is mediated by the central chemoreceptors, while **20-30%** is mediated by the peripheral chemoreceptors.
*   *Clinical Note:* If $CO_2$ concentration in inspired air exceeds 7%, it leads to severe accumulation of $CO_2$ causing central nervous system depression, confusion, and eventually CO2 narcosis and coma.

#### B. Response to Oxygen ($PO_2$)
*   Oxygen levels have very little direct effect on the respiratory center. The response is mediated **entirely** by the peripheral chemoreceptors.
*   The Type I glomus cells are remarkably sensitive to drops in arterial $PO_2$, especially when it falls below **60-70 mm Hg**.
*   When $PO_2$ drops, oxygen-sensitive potassium channels close in the glomus cells, leading to cell depolarization, opening of voltage-gated $Ca^{2+}$ channels, and exocytosis of neurotransmitters that stimulate the afferent nerve endings.
*   The system acts as an "emergency mechanism" to significantly boost ventilation when hypoxia becomes life-threatening.

#### C. Response to Hydrogen Ions ($H^+$ / pH)
*   A decrease in arterial pH (systemic acidosis, such as [[metabolic acidosis]] in diabetic ketoacidosis) rapidly stimulates ventilation.
*   Because $H^+$ crosses the blood-brain barrier very slowly, the rapid compensation to systemic acidosis is driven almost entirely by the peripheral chemoreceptors (specifically the carotid bodies).
*   The resulting hyperventilation (e.g., [[Kussmaul breathing]]) blows off $CO_2$, reducing the total acid load of the blood as a compensatory mechanism.

---

### Comparison of Central vs. Peripheral Chemoreceptors

| Feature | Central Chemoreceptors | Peripheral Chemoreceptors |
| :--- | :--- | :--- |
| **Location** | Ventrolateral surface of the medulla oblongata | Carotid bodies and aortic bodies |
| **Primary Stimulus** | $H^+$ concentration in the cerebrospinal fluid | Decreased arterial $PO_2$, increased $PCO_2$, increased $H^+$ |
| **Response to Hypoxia ($O_2 \downarrow$)** | Unresponsive (Severe hypoxia may actually depress the center) | Highly responsive (The only oxygen sensors for ventilation) |
| **Response Time** | Slow (Takes minutes for $CO_2$ to diffuse and change CSF pH) | Fast (Can respond to beat-to-beat changes in arterial blood) |
| **Blood-Brain Barrier** | Protected by it ($H^+$ cannot easily cross) | Not protected (Directly exposed to arterial blood) |
| **Contribution to $CO_2$ response** | Accounts for 70-80% of the total ventilatory response | Accounts for 20-30% of the total ventilatory response |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
