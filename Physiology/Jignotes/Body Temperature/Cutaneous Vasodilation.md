---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 793
---

# Cutaneous Vasodilation

### Cutaneous Vasodilation in Thermoregulation

**Cutaneous vasodilation** is a vital physiological mechanism for heat dissipation and the maintenance of a stable core body temperature. It involves the widening of blood vessels in the skin, which redirects warm blood from the body's core to the periphery, allowing heat to be lost to the environment through radiation, conduction, and convection.

#### Anatomy of Cutaneous Circulation
The architecture of the cutaneous circulation is uniquely designed for rapid shifts in blood volume to regulate temperature.
*   **Arteriovenous anastomoses (AV shunts):** The skin contains extensive, direct connections between arterioles and venules that entirely bypass the capillary bed. 
*   **Locations:** These shunts are exceptionally dense in apical skin regions, such as the ear lobes, hands, feet, fingers, and toes.
*   **Innervation:** The cutaneous vessels are richly innervated by sympathetic vasoconstrictor fibers but notably *lack* direct vasodilator nerves.
*   **Microcirculatory pathway:** Arterioles $\rightarrow$ Meta-arterioles $\rightarrow$ Hair pin shaped capillaries $\rightarrow$ Collecting venules $\rightarrow$ Venules $\rightarrow$ Subpapillary venous plexus.

> [!warning] Diagram Alert
> flowchart showing the microcirculatory pathway of cutaneous circulation and arteriovenous anastomoses bypassing the capillary bed to reach the subpapillary venous plexus

#### Mechanisms of Cutaneous Vasodilation
Because human skin generally lacks direct vasodilator innervation, cutaneous vasodilation is achieved through two distinct, integrated mechanisms:

1. **Reduction in Sympathetic Vasoconstrictor Tone (Passive Vasodilation):**
   * Under basal conditions, the [[Autonomic Nervous System|sympathetic nervous system]] maintains a continuous resting vascular tone via the release of [[norepinephrine]], which acts on alpha-1 adrenergic receptors to keep vessels partially constricted.
   * When core body temperature rises, [[thermoreceptors]] stimulate the anterior hypothalamus (the body's central thermostat).
   * This triggers an inhibition of the medullary vasomotor center, leading to a drastic reduction in sympathetic tone.
   * The withdrawal of norepinephrine allows the smooth muscles of the arteriovenous anastomoses to passively relax, flooding the subpapillary venous plexus with warm blood.

2. **Local Chemical Mediators (Active Vasodilation via Sweating):**
   * Heat stress activates sympathetic cholinergic fibers that innervate the sweat glands.
   * The activation of these glands leads to the local enzymatic production of **[[bradykinin]]**.
   * Bradykinin is a potent local vasodilator paracrine that diffuses to adjacent blood vessels, causing intense cutaneous vasodilation that parallels the sweating response, maximizing heat loss.

#### Specialized Cutaneous Vascular Responses

##### 1. The Triple Response of Lewis
When the skin is firmly stroked with a blunt, pointed instrument, a localized vascular response occurs due to both direct mechanical and neural mechanisms:
*   **Red Reaction:** Appears in ~10 seconds. It is caused by direct capillary dilation in response to mechanical pressure.
*   **Wheal (Local edema):** Localized swelling occurs due to increased capillary permeability and subsequent fluid extravasation.
*   **Flare:** A diffuse, mottled reddening surrounding the site of injury. This is mediated by an **[[axon reflex]]**.
    *   Impulses initiated by the noxious stimulus travel antidromically (backward) down branches of sensory nerve fibers.
    *   This abnormal conduction triggers the release of **substance P** and **calcitonin gene-related peptide** (CGRP) at the vascular smooth muscle, both of which are powerful vasodilators.

##### 2. Cold-Induced Vasodilation (Lewis-Hunting Response)
*   **Initial Response:** Exposure to severe cold (0°C to 15°C) initiates intense [[cutaneous vasoconstriction]] to preserve core heat.
*   **Secondary Response:** Prolonged exposure triggers alternating periods of vasoconstriction and vasodilation. 
*   **Physiological Purpose:** This cyclical vasodilation prevents severe tissue hypoxia, ischemic necrosis, and frostbite in the extremities while continuing to limit overall body heat loss. It is the reason individuals in cold environments develop flushed, rosy cheeks.

#### Factors Regulating Cutaneous Blood Flow

| Stimulus / Factor | Effect on Cutaneous Vessels | Primary Mechanism / Mediator |
| :--- | :--- | :--- |
| **Increased [[Core Temperature]]** | Vasodilation | Decreased sympathetic tone, local bradykinin production |
| **Decreased Core Temperature** | Vasoconstriction | Increased sympathetic tone (via norepinephrine) |
| **Local Skin Trauma / Noxious Stimuli** | Vasodilation (Flare) | Axon reflex releasing Substance P and CGRP |
| **Prolonged Severe Cold Exposure** | Vasodilation | Lewis-Hunting response |

#### Clinical Applications & Applied Physiology

*   **Circulatory Shock (Hypovolemic):** In states of shock, preserving perfusion to vital organs (brain and heart) is paramount. Massive sympathetic stimulation induces intense cutaneous vasoconstriction, which effectively auto-transfuses blood from the cutaneous blood reservoir into the central circulation. This renders the patient's skin cold, pale, and clammy. *Clinical Note:* Covering a patient in shock with heavy blankets is contraindicated; externally applied heat will induce cutaneous vasodilation, diverting blood back to the skin and exacerbating the systemic hypotension.
*   **[[Fever]] (Defervescence):** When a fever "breaks" and the elevated hypothalamic set point suddenly drops back to normal, the brain perceives the current core body temperature as abnormally high. The body responds with rapid cutaneous vasodilation and profuse [[Sweating Mechanism|sweating]] to cool down to the new set point.
*   **[[Heatstroke]]:** This life-threatening condition occurs when the body's primary thermoregulatory mechanisms (like sweating and cutaneous vasodilation) fail or are completely overwhelmed by extreme environmental heat. When heat dissipation pathways collapse, core body temperature rises uncontrollably (>105°F), leading to central nervous system depression and multi-organ failure.

**Mnemonic for the Triple Response of Lewis:**
**RWF** – **R**eally **W**arm **F**ingers
*   **R**ed reaction (Local capillary dilation)
*   **W**heal (Increased permeability)
*   **F**lare (Axon reflex / Arteriolar dilation)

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
