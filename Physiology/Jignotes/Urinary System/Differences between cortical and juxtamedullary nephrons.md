---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 302
---

# Differences between cortical and juxtamedullary nephrons

### Differences Between Cortical Nephrons and Juxtamedullary Nephrons

> [!warning] Diagram Alert
> comparison of a cortical nephron and a juxtamedullary nephron showing their depth in the renal cortex and medulla along with their associated blood vessels

#### 1. General Overview
*   **Cortical Nephrons**: Make up the vast majority (**80-85%**) of all nephrons in the human [[kidney]]. They are primarily responsible for basic **urine formation** and the **excretion of waste products**.
*   **Juxtamedullary Nephrons**: Make up the remaining **15-20%** of nephrons. They play a highly specialized and essential role in **urine concentration** through the countercurrent multiplier mechanism.

#### 2. Anatomical Differences
*   **Location of the Renal Corpuscle**:
    *   *Cortical*: The renal corpuscle (which contains the glomerulus and Bowman's capsule) is located in the **superficial layers** (outer region) of the renal cortex.
    *   *Juxtamedullary*: The renal corpuscle is located in the **juxtamedullary region** of the renal cortex, which is the inner region lying just above the corticomedullary junction.
*   **Size of the Glomerulus**:
    *   *Cortical*: Generally **smaller** in size.
    *   *Juxtamedullary*: Generally **larger** in size.
*   **Length of the [[Loop of Henle]]**:
    *   *Cortical*: **Short**; it penetrates only a short distance into the renal medulla.
    *   *Juxtamedullary*: **Long**; it extends deep into the inner medulla, in some cases reaching all the way to the tips of the renal papillae.
*   **Presence of the Thin Ascending Limb**:
    *   *Cortical*: A thin ascending limb is typically **absent**.
    *   *Juxtamedullary*: A thin ascending limb is **present** as a distinct segment of the Loop of Henle.
*   **Vascular Supply (Post-Efferent Vessels)**:
    *   *Cortical*: The efferent arteriole branches extensively to form the **[[peritubular capillaries]]** that surround the entire tubular system within the renal cortex.
    *   *Juxtamedullary*: The efferent arteriole extends down into the outer medulla and divides into specialized, hairpin-shaped vascular loops called the **[[vasa recta]]**. The vasa recta extend downward into the renal medulla, lying side-by-side with the long loops of Henle.

#### 3. Functional Differences
*   **Primary Physiological Role**:
    *   *Cortical*: Major contributor to **glomerular filtration**, tubular reabsorption, and routine waste excretion.
    *   *Juxtamedullary*: Crucial for creating the hyperosmolar medullary interstitium. This gradient is absolutely necessary for **urine concentration** when the body needs to conserve water.
*   **Renin Content**:
    *   *Cortical*: Contains **more** renin within the [[juxtaglomerular apparatus]].
    *   *Juxtamedullary*: Contains **less** renin.

#### 4. Summary Table of Differences

| Feature | Cortical Nephrons | Juxtamedullary Nephrons |
| :--- | :--- | :--- |
| **Abundance** | ~85% | ~15% |
| **Location of Renal Corpuscle** | Superficial/outer renal cortex | Inner cortex, near the renal medulla |
| **Size of Glomerulus** | Smaller | Larger |
| **Loop of Henle** | Short | Long |
| **Depth in Medulla** | Only to the outer medulla | Deep into the inner medulla / renal papillae |
| **Thin Ascending Limb** | Absent | Present |
| **Post-Efferent Vessels** | Peritubular capillaries | Vasa recta and peritubular capillaries |
| **Renin Content** | More | Less |
| **Primary Function** | Routine urine formation & waste excretion | Hyperosmolar gradient creation & urine concentration |

#### Mnemonic to Remember Juxtamedullary Features
**J**uxtamedullary **L**oves **C**oncentrating **V**ery **D**eep urine!
*   **J**uxtamedullary
*   **L**arge glomerulus & **L**ong loop
*   **C**oncentrates urine
*   **V**asa recta present
*   **D**eep into the medulla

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
