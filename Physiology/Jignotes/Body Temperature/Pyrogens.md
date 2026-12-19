---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 794
---

# Pyrogens

### Definition
Pyrogens are specialized chemical substances that induce [[fever]] (hyperpyrexia) by raising the set-point of the hypothalamic temperature-control center. When the hypothalamic thermostat is reset to a higher value, the body initiates heat-production and heat-conservation mechanisms (like shivering and [[cutaneous vasoconstriction]]) to reach the new, elevated temperature.

### Classification of Pyrogens
Pyrogens are broadly classified into two main categories based on their origin:

| Feature | Exogenous Pyrogens | Endogenous Pyrogens (EPs) |
| :--- | :--- | :--- |
| **Origin** | Originate from outside the body. | Produced internally by the body's own immune cells. |
| **Source** | Microorganisms, bacterial toxins (e.g., [[Septic Shock\|endotoxin]]/lipopolysaccharide), viruses, or fungi. | [[Monocytes]], [[macrophages]], and [[Kupffer cells]] of the liver. |
| **Nature** | Typically structural components or toxins of pathogens. | [[Cytokines]] (polypeptides) secreted during the [[Termination of Acute Inflammatory Response\|inflammatory response]]. |
| **Mechanism** | Act by stimulating host immune cells to release EPs. | Act directly on the brain to stimulate the synthesis of [[prostaglandins]]. |

#### Key Endogenous Pyrogens
The primary cytokines that act as endogenous pyrogens include:
*   **Interleukin-1β (IL-1β)**
*   **Interleukin-6 (IL-6)**
*   **Tumor necrosis factor-α (TNF-α)**
*   **Interferon-β (IFN-β)**
*   **Interferon-γ (IFN-γ)**

> **Mnemonic to remember major Endogenous Pyrogens:**
> **"Fever Is Too Intense"**
> **F**ever (Fever-causing cytokines)
> **I**L-1 & IL-6
> **T**NF-α
> **I**nterferons (IFN-β, IFN-γ)

### Mechanism of Action (Pathogenesis of Fever)
The physiological mechanism by which pyrogens induce a febrile response is a multi-step cascade involving the immune system and the [[central nervous system]]:

1. **Introduction of Pathogen:** Exogenous pyrogens (e.g., bacterial [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]]) enter the body and are recognized by the immune system.
2. **Release of Cytokines:** Toxins act on phagocytic cells (such as macrophages and monocytes), stimulating them to produce and secrete endogenous pyrogens (IL-1, IL-6, TNF-α) into the systemic circulation.
3. **Action at the Blood-Brain Barrier:** These polypeptide cytokines are too large to easily cross the normal Blood-Brain Barrier. Instead, they act on the organum vasculosum of the lamina terminalis (**OVLT**)—a specialized circumventricular organ that lacks a tight blood-brain barrier.
4. **Prostaglandin Synthesis:** The activation of the OVLT triggers the local endothelial cells and adjacent structures to synthesize prostaglandins, specifically **Prostaglandin E2 (PGE2)**.
5. **Resetting the Thermostat:** PGE2 binds to **EP3 receptors** on neurons located in the **preoptic area of the hypothalamus**.
6. **Fever Generation:** This receptor binding resets the hypothalamic set-point to a higher temperature. The body perceives its current normal temperature as "too cold" and initiates shivering (to generate heat) and vasoconstriction (to conserve heat) until the body core temperature matches the new set-point, clinically manifesting as "chills."

> [!warning] Diagram Alert
> Flowchart depicting the sequential pathogenesis of fever from exogenous pyrogen entry to the resetting of the hypothalamic thermostat via prostaglandin E2

### Physiological Significance of Pyrogen-Induced Fever
While often uncomfortable, the fever induced by pyrogens acts as an essential defense mechanism against infection:
*   **Enzymatic Enhancement:** Elevated temperature induces optimal enzymatic activity that aids in killing invading organisms.
*   **Immune Stimulation:** Enhances the production of [[antibodies]] and boosts the overall efficiency of [[Functions of Blood|white blood cells]].
*   **Bacteriostatic Effect:** High body temperatures can directly inhibit the replication of some microorganisms (e.g., high fever kills malarial parasites).

### Applied Physiology
*   **Chills**: When pyrogens rapidly raise the hypothalamic set-point (e.g., to 103°F), the blood temperature is temporarily lower than the new set-point. The patient experiences intense cold and shivering (chills) until the core temperature rises to meet the new set-point.
*   **Crisis (Flush)**: When the pyrogen is cleared or neutralized, the set-point drops back to normal (98.6°F). The body is now "too hot" relative to the thermostat, triggering intense [[Sweating Mechanism|sweating]] and [[cutaneous vasodilation]] to dissipate heat.
*   **Pharmacological Intervention**: Antipyretic drugs (like aspirin or NSAIDs) reduce fever not by destroying pyrogens, but by inhibiting the enzyme cyclooxygenase, thereby preventing the synthesis of Prostaglandin E2 in the Adrenal Gland.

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
