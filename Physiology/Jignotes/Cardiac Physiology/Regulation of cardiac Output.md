---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 207
---

### Regulation of Cardiac Output

[[Cardiac output]] is defined as the volume of blood ejected by each ventricle per minute. It provides vital information regarding the efficiency of cardiac pumping and cardiovascular health.

**Formula & Normal Values:**

- **Equation:** `Cardiac output` = Stroke volume x `Heart rate
- **Normal Value:** 5 to 6 L/min in a resting adult (approximately 8% of body weight).
- **[[Cardiac index]]:** `Cardiac output` divided by body surface area (Normal: ~3.2 L/min/m²).

> [!warning] Diagram Alert
> flowchart showing the intrinsic and extrinsic regulation of cardiac output, including neural, humoral, and autoregulatory factors

#### Major Determinants of Cardiac Output

The regulation of cardiac output is strictly governed by four major determinants:

1.  **Preload**: The end-diastolic volume (EDV) or the degree of stretch of the myocardium before contraction.
2.  **Afterload**: The peripheral vascular resistance against which the ventricle must pump blood.
3.  **Myocardial contractility**: The intrinsic strength of the [[cardiac muscle]] independent of preload and afterload.
4.  **Heart rate**: The frequency of cardiac cycles per minute.
    _(Note: Preload and Afterload are considered "coupling factors" because they constitute a functional coupling between the heart and the [[blood vessels]])._

> **Mnemonic for Determinants of Cardiac Output:**
> **CHAP**
> **C**ontractility
> **H**eart rate
> **A**fterload
> **P**reload

---

### I. Intrinsic Autoregulation (Regulation of Stroke Volume)

The heart possesses intrinsic mechanisms to adapt to changes in hemodynamic conditions, independent of external innervation.

- **Heterometric Regulation (Frank-Starling mechanism):**
  - States that an increased [[venous return]] leads to an increased end-diastolic volume, which stretches the myocardial muscle fibers.
  - This initial lengthening of the muscle fibers increases myocardial contractility, resulting in a more forceful contraction and an increased stroke volume.
  - It ensures that the volume of blood flowing into the heart is automatically pumped into the [[Duplex doppler ultrasound#Arterial System|arterial system]] without delay.
- **Homometric Regulation (Anrep effect):** 
  - Regulation of cardiac output driven by changes in afterload or [[peripheral resistance]], independent of initial muscle fiber length.
- **Rate-Induced Regulation (Bowditch phenomenon / Staircase phenomenon):**
  - Within physiological limits, an increase in heart rate progressively increases the force of contraction (frequency-force relationship).

### II. Extrinsic Regulation

Extrinsic control is orchestrated by neural, humoral, and chemical factors that modulate both heart rate and myocardial contractility.

#### 1. Neural Regulation (Autonomic Control)

The [[autonomic nervous system]] exerts powerful control over the heart via sympathetic and parasympathetic divisions.

| Feature                  | Sympathetic nervous system                              | Parasympathetic nervous system (Vagus nerve)               |
| :----------------------- | :------------------------------------------------------ | :--------------------------------------------------------- |
| **Neurotransmitter**     | [[Norepinephrine]] and [[Epinephrine]]                  | [[Acetylcholine]]                                          |
| **Primary Receptor**     | Beta-1 adrenergic receptors                             | [[Muscarinic receptors]]                                   |
| **Chronotropic Effect**  | Positive (Increases heart rate up to 180-200 beats/min) | Negative (Decreases heart rate)                            |
| **Inotropic Effect**     | Strongly Positive (Increases force of contraction)      | Mildly Negative (Decreases contractility, mainly in atria) |
| **Overall effect on CO** | Can increase cardiac output 2 to 3-fold                 | Can decrease cardiac output by 50% or more                 |

#### 2. Hormonal Regulation

Circulating hormones significantly influence myocardial performance:

- **[[Catecholamines]]:** Epinephrine and Norepinephrine from the [[adrenal medulla]] have direct positive inotropic and chronotropic effects.
- **[[Glucagon]]:** Increases intracellular [[cyclic AMP]] (cAMP), facilitating opening of [[Methods of Transport Across cell Membrane|calcium channels]] and calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum\|sarcoplasmic reticulum]], causing positive inotropic and chronotropic effects.
- **[[Insulin]]:** Possesses a direct positive inotropic effect on the [[heart]].
- **[[Thyroid hormones]] ([[Thyroxine]]):** Increases heart rate, stroke volume, and cardiac output, while decreasing systemic vascular resistance.

#### 3. Chemical and Ionic Factors

- **[[Hypoxia]], [[Hypercapnia]], and [[Acidosis]]:** Depress the myocardium by reducing intracellular pH, which decreases calcium release from the sarcoplasmic reticulum and reduces myofilament sensitivity to [[calcium]].

---

### III. Role of Venous Return and Peripheral Resistance

- **Venous Return Dominance:** Under normal, unstressed conditions, cardiac output is controlled almost entirely by peripheral factors that determine venous return. The heart functions as an automaton, pumping the exact volume of blood returning from the systemic circulation.
- **Inverse Relationship with Resistance:** When arterial blood pressure is constant, long-term cardiac output varies reciprocally with total peripheral resistance.
  - _Vasodilation_ (decreased resistance) $\rightarrow$ Increases cardiac output.
  - _Vasoconstriction_ (increased resistance) $\rightarrow$ Decreases cardiac output.

---

### IV. Pathological Variations in Cardiac Output

Certain clinical and physiological conditions alter the structural and functional capacity of the heart, rendering it "hypereffective" or "hypoeffective".

- **Hypereffective Heart (Increased Cardiac Output):**
  - Result of intense nervous excitation (sympathetic drive).
  - Result of myocardial hypertrophy (e.g., in endurance athletes, increased heart muscle mass significantly enhances pumping capability).
- **Hypoeffective Heart (Decreased Cardiac Output):**
  - Myocardial infarction (coronary artery blockage).
  - Severe [[Systemic hypertension|hypertension]] (increased pressure load).
  - [[Valvular heart disease]] and [[congenital heart disease]].
  - [[Myocarditis]] and cardiac hypoxia.
  - Inhibition of nervous excitation to the heart.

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
