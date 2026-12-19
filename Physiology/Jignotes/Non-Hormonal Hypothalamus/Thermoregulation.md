---
status: pending
tags: []
subject: Physiology
topic: Non-Hormonal Hypothalamus
up: 1318
---

# Thermoregulation

### Principles of Thermoregulation

Thermoregulation is the physiological process by which homeothermic organisms (like humans) maintain a relatively constant core body temperature within a narrow range, typically around 37°C or 98.6°F, despite wide variations in environmental temperatures. 

The Adrenal Gland acts as the body's primary thermostat, integrating sensory information and triggering autonomic, endocrine, and behavioral responses to maintain the temperature set point.

---

### The Hypothalamic Thermostat

The hypothalamus is anatomically and functionally divided into two distinct regions responsible for reacting to different thermal stresses.

#### 1. Anterior Hypothalamus (Heat Loss Center)
*   **Function:** Integrates responses to heat and prevents [[hyperthermia]].
*   **Mechanism:** Stimulation of this region elicits heat-dissipating mechanisms such as [[cutaneous vasodilation]] and [[Sweating Mechanism|sweating]].
*   **Lesion Effects:** Destruction or lesions in the anterior hypothalamus result in severe hyperthermia, with core temperatures potentially reaching up to 43°C (109.4°F).

#### 2. Posterior Hypothalamus (Heat Conservation Center)
*   **Function:** Integrates responses to cold to prevent [[hypothermia]].
*   **Mechanism:** Controls reflexes that generate heat, such as shivering, and conserves heat.
*   **Lesion Effects:** Lesions cause the organism to lose its ability to regulate against cold, causing body temperature to fall toward the temperature of the environment (poikilothermic effect).

> **Mnemonic:** 
> **A/C** in the front, **Heater** in the back!
> **A**nterior Hypothalamus = **C**ooling (responds to heat).
> Posterior Hypothalamus = **Heater** (responds to cold).

---

### Afferent Sensory Inputs

The hypothalamus integrates temperature information from multiple [[thermoreceptors]]. Each of the following sources contributes approximately 20% of the integrated thermal information:
*   Skin thermoreceptors (primarily cold receptors).
*   Deep tissue receptors.
*   Spinal cord.
*   Extrahypothalamic portions of the brain.
*   The hypothalamus itself (central thermoreception).

*Threshold temperatures for responses:*
*   **37.0°C:** Sweating and cutaneous vasodilation begins.
*   **36.8°C:** [[Cutaneous vasoconstriction]] begins.
*   **36.0°C:** [[Nonshivering thermogenesis]] begins.
*   **35.5°C:** Shivering begins.

---

### Efferent Thermoregulatory Responses

The body utilizes specific effector mechanisms to adjust to thermal stress, broadly categorized into heat loss and heat production/conservation.

| Mechanism Type | Response to Cold (Posterior Hypothalamus) | Response to Heat (Anterior Hypothalamus) |
| :--- | :--- | :--- |
| **Heat Transfer / Loss** | **Decreased Heat Loss:**<br>• Cutaneous vasoconstriction<br>• Curling up (reduces surface area)<br>• Horripilation (piloerection) | **Increased Heat Loss:**<br>• Cutaneous vasodilation<br>• Sweating<br>• Increased respiration |
| **Heat Production** | **Increased Heat Production:**<br>• Shivering<br>• Increased hunger & voluntary activity<br>• Increased secretion of [[norepinephrine]] and [[epinephrine]] | **Decreased Heat Production:**<br>• Anorexia<br>• Apathy and inertia |

*Note: In addition to shivering, nonshivering thermogenesis plays a role in cold adaptation, particularly utilizing [[brown fat]] which contains UCP1 (thermogenin) to uncouple mitochondrial oxidative phosphorylation and dissipate the proton gradient as heat. This process is highly dependent on synergistic actions of [[thyroid hormones]] and the [[Autonomic Nervous System|sympathetic nervous system]].*

---

### Pathophysiology of Thermoregulation

#### [[Fever]] (Pyrexia)
Fever represents an elevation of the body temperature due to an abnormally high resetting of the hypothalamic set point.

**Pathogenesis of Fever:**
1.  Toxins from bacteria (e.g., endotoxins) act on [[monocytes]], [[macrophages]], and [[Kupffer cells]].
2.  These immune cells release [[Cytokines\|cytokines]] such as IL-1beta, [[Cytokines|IL-6]], IFN-beta, IFN-gamma, and [[Biological DMARDs TNF-alpha inhibitors\|TNF-alpha]].
3.  These circulating cytokines act as endogenous pyrogens.
4.  Because cytokines are large polypeptides that do not easily cross the blood-brain barrier, they act on the organum vasculosum of the lamina terminalis (OVLT), which is a circumventricular organ.
5.  Activation of the OVLT stimulates the preoptic area of the hypothalamus to synthesize and release [[prostaglandins]] (specifically PGE2).
6.  Prostaglandins raise the temperature set point of the hypothalamus, leading to fever.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of fever: from bacterial endotoxins activating macrophages to cytokine release, action on the OVLT, prostaglandin synthesis, and the subsequent raising of the hypothalamic temperature set point.

**Clinical Stages of Fever:**
*   **Chills:** When the hypothalamic set point is suddenly raised (e.g., to 103°F), the current blood temperature is perceived as "cold". The body responds with cutaneous vasoconstriction and shivering to generate heat until the new set point is reached.
*   **Crisis (Flush):** When the factor causing the fever is removed, the set point suddenly drops back to normal. The body responds with intense sweating and cutaneous vasodilation to dissipate the excess heat.

#### Heatstroke
Occurs when environmental heat overwhelms the body's thermoregulatory competence, raising the core temperature to dangerous levels.
*   If the air is 100% humidified or the body is submerged in water, body temperature can rise even if environmental temperatures are as low as 94°F. 
*   Heavy physical work can lower the critical threshold for heatstroke to 85°F–90°F in humid conditions.
*   Often characterized by a failure of the sweating mechanism and potentially fatal central nervous system depression.

#### Hypothermia
Defined as an extreme drop in body temperature. 
*   Metabolic and physiological processes, including heart rate and respiration, drastically slow down. 
*   At rectal temperatures of about 28°C (82.4°F), the body loses its ability to spontaneously return its temperature to normal, and external rewarming is required.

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
