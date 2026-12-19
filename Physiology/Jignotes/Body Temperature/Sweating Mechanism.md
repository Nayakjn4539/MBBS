---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 788
---

# Sweating Mechanism

### Neural Regulation of Sweating
*   **Thermoregulatory Center:** The sweating reflex is primarily controlled and initiated by the anterior hypothalamus-preoptic area.
*   **Efferent Pathway:** When stimulated by excess heat or electrical impulses, nerve signals travel from the Adrenal Gland through autonomic pathways in the spinal cord and exit via the sympathetic outflow directly to the skin.
*   **Unique Innervation:** Unlike the vast majority of sympathetic targets which use norepinephrine, the sweat glands are uniquely innervated by cholinergic nerve fibers. This means these postganglionic sympathetic fibers secrete [[acetylcholine]].
*   **Hormonal Influence:** During periods of physical exercise, the [[adrenal medulla]] secretes large amounts of [[epinephrine]] and [[norepinephrine]]. Even though sweat glands lack direct adrenergic nerve innervation, they can be directly stimulated by these circulating [[catecholamines]] to facilitate rapid heat dissipation.

### Anatomy of the Sweat Gland
The sweat gland is a simple tubular structure that is functionally and anatomically divided into two primary parts:
1. **Deep Coiled Glandular Portion:** Located in the deep dermis or subcutaneous tissue, where the primary fluid is secreted.
2. **Duct Portion:** Passes outward through the dermis and [[epidermis]] to form a pore on the skin surface, functioning to modify the fluid's electrolyte composition as it flows.

> [!warning] Diagram Alert
> cross section of a sweat gland showing the deep coiled glandular portion forming the primary protein free secretion and the duct portion modifying electrolytes

### Formation and Modification of Sweat
The production of sweat occurs in a two-step physiological process:

1. **Primary Secretion:** The deep glandular portion actively secretes a fluid called the primary secretion. This fluid is essentially a protein-free filtrate of [[Blood|blood plasma]]. 
2. **Ductal Modification:** As the primary secretion travels through the duct towards the skin surface, sodium ions and chloride ions are actively reabsorbed into the tissues. The degree of electrolyte reabsorption heavily depends on the rate of sweat production.

| Condition | Sweat Flow Rate | Ion and Water Reabsorption | Final Sweat Composition |
| :--- | :--- | :--- | :--- |
| **Light Sweating (Rest/Cool)** | Slow | Almost all [[sodium]] and chloride are actively reabsorbed by the duct. Because the flow is slow, most of the water is also reabsorbed. | Very dilute with low sodium and chloride concentrations. Because water is removed, waste products are highly concentrated (urea is 2x plasma, [[Lactic Acid Formation\|lactic acid]] 4x plasma, and [[potassium]] 1.2x plasma). |
| **Heavy Sweating (Exercise/Hot)** | Rapid | The duct reabsorbs only slightly more than half of the sodium chloride. Due to the rapid transit time, very little water is reabsorbed. | Higher volume. sodium and chloride concentrations can reach 50-60 mEq/L in an unacclimatized person (about half of plasma concentration). Other constituents like urea and lactic acid are only moderately concentrated. |

### Associated Cutaneous Changes
*   **Chemical Vasodilation:** The act of sweating is accompanied by active vasodilation in the cutaneous vascular bed, which helps bring warm blood to the surface to increase heat transfer. This response is partially driven by [[kinins]] that are locally released from the active sweat glands.

### Mnemonic
To easily remember the unique, paradoxical innervation of sweat glands, use this mnemonic:
**S**weaty **P**eople **C**an't **A**ct **N**ormal
*   **S**ympathetic
*   **P**ostganglionic
*   **C**holinergic
*   **A**cetylcholine (The neurotransmitter used)
*   **N**ot Norepinephrine!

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
