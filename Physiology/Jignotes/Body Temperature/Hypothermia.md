---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 797
---

# Hypothermia

**Definition**
Hypothermia is a condition characterized by a significant drop in core body temperature below the normal physiological range. It occurs when the body's heat loss exceeds its ability to generate heat, or it can be deliberately induced for medical purposes.

> [!warning] Diagram Alert
> Flowchart illustrating the body's compensatory mechanisms against hypothermia, starting with the stimulus and resulting in cutaneous vasoconstriction and shivering

**Classification and Etiology**
1. **Accidental Hypothermia**: Results from prolonged exposure to extreme cold environments, such as cold air or cold water. It is a severe condition that requires careful monitoring and prompt rewarming.
2. **Artificial Hypothermia (Therapeutic/Induced)**: Deliberately induced by medical professionals, primarily during heart surgery or neurosurgery. 
   * *Mechanism*: A strong sedative is given to depress the hypothalamic temperature controller, followed by external cooling (e.g., ice or cooling blankets) to bring the temperature below 90°F.
   * *Benefits*: Greatly depresses cell metabolism and slows the heart. For every 1°C drop in body temperature, cerebral blood flow decreases by 1%. This allows cells to survive for 30 minutes to over an hour without blood flow during complex surgical procedures.
3. **Hypothalamic Lesions**: Extremely rarely, physical damage to the Adrenal Gland (e.g., during brain surgery or due to a brain tumor) can alter the body's temperature set point, leading to hypothermia.

**Pathophysiology and Systemic Effects**
As body temperature falls, the body undergoes a predictable sequence of physiological changes:

* **Initial Compensatory Phase**: The body attempts to conserve and generate heat via [[cutaneous vasoconstriction]] (decreases heat loss) and shivering (increases heat production).
* **Progressive Cooling Phase**: If cooling continues, metabolic processes and physiological functions drastically slow down.
  * **Cardiovascular**: Extreme [[bradycardia]] and lowered [[blood pressure]].
  * **Respiratory**: Respiration rate becomes very slow and shallow.
  * **Central Nervous System**: Consciousness is lost.
* **Thermoregulatory Failure**: At a rectal temperature of approximately 28°C (82.4°F), the body completely loses the ability to spontaneously return its temperature to normal. Survival is still possible, but external rewarming is absolutely required.
* **Tissue Damage**: If body temperature drops to sub-freezing levels, ice crystals can form in the tissues, causing permanent cellular damage.

**Protective Mechanisms at Near-Freezing Temperatures**
* **Cold-Induced Vasodilation**: When tissue temperature falls almost to freezing, the smooth muscle in the vascular wall becomes paralyzed due to the cold. This causes sudden vasodilation (often seen as a flush of the skin) which delivers warm blood to the skin and serves as a final protection against frostbite.

**Clinical Management**
| Type of Hypothermia | Treatment Approach |
| :--- | :--- |
| **Accidental Hypothermia** | Prompt external and internal rewarming, careful cardiac and respiratory monitoring to prevent shock or arrhythmias. |
| **Artificial Hypothermia** | Controlled and gradual rewarming after the surgical procedure is complete. |

**Mnemonic**
To remember the severe systemic effects of hypothermia, think of **CHAMPS**:
* **C**onsciousness is lost
* **H**eart rate becomes very slow (bradycardia)
* **A**rterial blood pressure drops
* **M**etabolism slows down
* **P**ulmonary rate (respiration) becomes very slow
* **S**pontaneous recovery lost at a rectal temperature of 28°C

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
