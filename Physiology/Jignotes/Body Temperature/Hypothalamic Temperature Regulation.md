---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 789
---

# Hypothalamic Temperature Regulation

The Adrenal Gland serves as the primary integration center and biological thermostat for the human body, meticulously maintaining the core body temperature within a narrow physiological range (approximately 37°C or 98.6°F). It achieves this by balancing [[Thermal protection of newborn#Heat Production|heat production]] and heat loss via a negative feedback reflex system.

#### The Hypothalamic Thermostat: Anatomical Centers
The regulation of body temperature is anatomically divided into two major hypothalamic zones:

*   **Anterior Hypothalamic-Preoptic Area**: 
    *   Functions primarily as the **heat-loss center**.
    *   Contains a high density of heat-sensitive neurons and a smaller number of cold-sensitive neurons. 
    *   Activation by warming the blood triggers mechanisms to dissipate heat.
    *   *Lesions here cause:* [[Hyperthermia]] due to inability to dissipate heat.
*   **Posterior Hypothalamus**: 
    *   Functions primarily as the **heat-conservation center**.
    *   Integrates cold sensory signals from the periphery and anterior hypothalamus.
    *   Activation triggers responses to generate and conserve body heat.
    *   *Lesions here cause:* [[Hypothermia]] in cold environments (or poikilothermia if large enough).

> **Mnemonic for Hypothalamic Centers:**
> **AC / PH**
> **A**nterior = **C**ooling (Acts like an Air Conditioner)
> **P**osterior = **H**eating 

> [!warning] Diagram Alert
> Sagittal view of the brain highlighting the anterior hypothalamic-preoptic area and posterior hypothalamus with corresponding pathways for heat loss and heat production

#### Afferent Sensory Inputs
The hypothalamus continuously monitors body temperature by integrating sensory inputs from multiple sources:
1.  **Central Thermoreceptors**: Located within the anterior hypothalamus itself; these detect the temperature of the blood perfusing the brain.
2.  **[[Peripheral Thermoreceptors]]**: Found predominantly in the skin and deep tissues (e.g., spinal cord, abdominal viscera). These are primarily cold receptors that send signals via the spinothalamic tract to the brainstem and ultimately to the posterior hypothalamus.

#### Effector Mechanisms (Outputs)
Once a deviation from the temperature set point is detected, the hypothalamus orchestrates a series of autonomic, somatic, endocrine, and behavioral responses.

| Mechanism Goal | Activated By | Physiological Responses |
| :--- | :--- | :--- |
| **Heat Loss** (Cooling) | Anterior Hypothalamus | **1. [[Cutaneous Vasodilation]]:** Inhibition of sympathetic centers dilates skin blood vessels, transferring heat to the environment.<br>**2. Sweating:** Cholinergic sympathetic fibers stimulate sweat glands for evaporative cooling.<br>**3. Behavioral:** Decreased voluntary activity, seeking cooler environments.<br>**4. Metabolic:** Anorexia, apathy, and inertia to reduce endogenous heat. |
| **Heat Production / Conservation** (Warming) | Posterior Hypothalamus | **1. [[Cutaneous Vasoconstriction]]:** Increased sympathetic tone constricts peripheral vessels.<br>**2. Shivering:** Involuntary rhythmic contraction of skeletal muscle generates massive metabolic heat.<br>**3. [[Nonshivering Thermogenesis]]:** Sympathetic activation of [[Nonshivering Thermogenesis\|brown adipose tissue]] ([[brown fat]]) via uncoupling protein-1 (UCP1 or thermogenin).<br>**4. Piloerection:** Sympathetic contraction of arrector pili muscles traps an insulating layer of air.<br>**5. Hormonal:** Increased secretion of [[epinephrine]] and [[thyroxine]] to boost basal metabolic rate. |

#### Pathophysiology of Fever (Pyrexia)
[[Fever]] occurs when the hypothalamic set point is pathologically elevated, causing the body to temporarily perceive its normal temperature as "too cold."

**Steps in Fever Generation:**
1.  **Invasion:** Exogenous [[pyrogens]] (e.g., bacterial [[Septic Shock|endotoxin]], lipopolysaccharides) enter the body.
2.  **Immune Activation:** Macrophages, monocytes, and Kupffer cells phagocytize pathogens and release **endogenous pyrogens** (cytokines such as Interleukin-1 (IL-1), Interleukin-6 (IL-6), Tumor Necrosis Factor-alpha (TNF-α), and Interferon-gamma).
3.  **Central Action:** These cytokines cannot easily cross the Blood-Brain Barrier. Instead, they act on the **Organum Vasculosum of the Lamina Terminalis (OVLT)**, a highly permeable circumventricular organ.
4.  **Prostaglandin Synthesis:** The OVLT and surrounding endothelial cells synthesize **Prostaglandin E2 (PGE2)** via the cyclooxygenase pathway.
5.  **Set Point Elevation:** PGE2 binds to **EP3 receptors** on the neurons of the preoptic area of the hypothalamus, suppressing their activity and effectively raising the temperature set point (e.g., to 103°F / 39.4°C).
6.  **The "Chills":** Because the actual blood temperature is now *lower* than the new set point, the posterior hypothalamus initiates heat-production mechanisms (vasoconstriction, shivering). The patient subjectively feels cold and experiences "chills" until the core temperature reaches the new set point.
7.  **The "Crisis" (Defervescence):** When the pyrogen is removed (or antipyretics like aspirin/NSAIDs inhibit PGE2 synthesis), the set point abruptly returns to normal (98.6°F / 37°C). The body perceives itself as "too hot" and triggers intense sweating and vasodilation to dissipate the excess heat.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of fever from macrophage activation to the resetting of the hypothalamic thermostat via PGE2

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
