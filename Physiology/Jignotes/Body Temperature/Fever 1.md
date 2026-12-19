---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 795
---

# Fever 1

### Definition of Fever
[[Fever]] (or pyrexia) is a state in which the body temperature is elevated above the normal range due to a resetting of the thermostat set point in the hypothalamic temperature-regulating center. During a fever, the thermoregulatory mechanisms behave as if they are adjusted to maintain body temperature at a new, higher level (e.g., above 37°C or 98.6°F).

### Etiology of Fever
Fever can be broadly triggered by both infectious and non-infectious causes:
*   **Infectious Conditions:** Infections by pathogenic organisms such as bacteria, viruses, fungi, and protozoa.
*   **Non-Infectious Conditions:** Tissue trauma, inflammatory diseases (e.g., [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]), tumors, and severe dehydration. Cases where the etiology cannot be immediately identified are labeled as pyrexia of unknown origin (PUO).
*   **Brain Lesions:** Surgical operations in the region of the Adrenal Gland or compression by a brain tumor can directly alter the set point, causing severe fever. 

### Pathogenesis and Mechanism of Fever
The sequence of events leading to the elevation of the hypothalamic set point is mediated by immune-brain communication. 

*Mnemonic to remember the sequence of fever pathogenesis:* 
**T**oxic **M**acrophages **C**an **O**ver-**P**roduce **P**rostaglandins
(**T**oxins → **M**acrophages → **C**ytokines → **O**VLT → **P**reoptic area → **P**rostaglandins)

1.  **Pathogen/Toxin Entry:** [[Streptococcus pyogenes#Toxins|Toxins]] (such as [[Septic Shock|endotoxin]] or lipopolysaccharide from gram-negative bacteria) enter the tissues or blood.
2.  **Immune Activation:** These toxins are phagocytized by blood leukocytes, [[tissue macrophages]], and [[Kupffer cells]].
3.  **Release of Endogenous Pyrogens:** The activated immune cells release [[Cytokines|cytokines]] (e.g., [[Cytokines\|interleukin-1]] (IL-1), interleukin-6 (IL-6), interferon-beta, interferon-gamma, and tumor necrosis factor-alpha (TNF-α)) into the circulation. These cytokines act as endogenous pyrogens.
4.  **Action on the Brain:** Circulating cytokines do not easily cross the standard Blood-Brain Barrier; instead, they act on the organum vasculosum of lamina terminalis (OVLT), a circumventricular organ that lacks a strict blood-brain barrier. 
5.  **Prostaglandin Synthesis:** The OVLT stimulates the preoptic area of the hypothalamus to increase local production of [[prostaglandins]], particularly prostaglandin E2 (PGE2). 
6.  **Resetting the Thermostat:** PGE2 binds to EP3 receptors on preoptic neurons, which alters the firing rate of the central thermoregulatory controller, effectively raising the thermostat set point.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of fever from macrophage activation to the resetting of the hypothalamic thermostat via prostaglandin e2

### Clinical Characteristics and Stages of Fever
When the hypothalamic set point is abruptly changed, the body transitions through distinct clinical phases to align the actual body temperature with the new set point.

| Stage | Mechanism | Clinical Presentation |
| :--- | :--- | :--- |
| **Chills Phase** | The thermostat set point is suddenly raised (e.g., to 103°F). The actual blood temperature is now lower than the new set point. The body initiates heat-producing and heat-conserving mechanisms. | Patient feels extremely cold. Exhibits [[cutaneous vasoconstriction]] (cold skin), horripilation, and shivering. Lasts until the body reaches the new set point. |
| **Plateau Phase** | The actual body temperature reaches the new elevated set point. | Patient feels neither hot nor cold; temperature is regulated normally but at a high level. |
| **Crisis or Flush** | The pyrogenic factor is removed, and the set point suddenly drops back to a normal, lower value. The actual body temperature is now higher than the new set point. | The body triggers heat-dissipating mechanisms, resulting in intense [[Sweating Mechanism\|sweating]] and sudden [[cutaneous vasodilation]] (hot, flushed skin). |

### Benefits and Hazards of Fever
*   **Benefits:** Fever has evolved as a defense mechanism. Elevated temperatures inhibit the growth of many microorganisms (bacteriostatic effect), induce bactericidal enzymatic activity, and enhance antibody production. 
*   **Hazards:** Prolonged fever can be harmful, causing a negative nitrogen balance, dehydration, and [[alkalosis]]. Rectal temperatures over 41°C (106°F) for prolonged periods can result in permanent brain damage. Temperatures exceeding 43°C commonly lead to [[Fever 1#Heat Stroke|heat stroke]] and death.

### Related Hyperthermic Conditions

#### Heat Stroke
Heat stroke occurs when the body's thermoregulatory competence is overwhelmed by an excessive environmental thermal load, causing progressive [[hyperthermia]]. 
*   **Pathophysiology:** Core temperatures rise beyond a critical threshold (105°F to 108°F), damaging tissues, especially the brain. It is exacerbated in highly humid conditions where evaporation from the skin is severely impaired. 
*   **Clinical Features:** Dizziness, abdominal distress, delirium, loss of consciousness, and circulatory shock due to loss of fluid and [[Normal maintenance fluid and electrolyte requirements|electrolytes]] in sweat. 
*   **Treatment:** Immediate rapid cooling via a cold-water bath, sponge cooling, or spray cooling. 

#### Malignant Hyperthermia
[[Malignant hyperthermia]] is a life-threatening, autosomal dominant genetic disorder affecting skeletal muscle.
*   **Pathophysiology:** A mutation primarily in the ryanodine receptor (RYR) causes massive, uncontrolled calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] when triggered by anesthetics (e.g., [[halothane]]) or succinylcholine. 
*   **Clinical Features:** Severe muscle rigidity, high fever, tachycardia, tachypnea, and cellular [[acidosis]]. It can lead to [[rhabdomyolysis]] and severe [[hyperkalemia]].
*   **Treatment:** Rapid cooling and administration of Dantrolene, a muscle relaxant that blocks the ryanodine receptor to inhibit further calcium release.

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
